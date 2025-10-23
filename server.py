import grpc
from concurrent import futures
import rule_engine_pb2
import rule_engine_pb2_grpc
import json

class RuleEngine:
    def __init__(self, rules_path="rules.json"):
        self.rules_path = rules_path
        self.load_rules()

    def load_rules(self):
        with open(self.rules_path, "r", encoding="utf-8") as f:
            self.rules = json.load(f)

    def run(self, user):
        for rule in self.rules:
            condition = rule["condition"]
            if eval(condition, {}, user):  # Güvenlik için sadece örnek
                final_price = eval(rule["action"], {}, user)
                return {
                    "message": rule["message"],
                    "final_price": final_price
                }

        return {"message": "No rule matched", "final_price": user["base_price"]}
        

class RuleEngineService(rule_engine_pb2_grpc.RuleEngineServiceServicer):
    def __init__(self):
        self.engine = RuleEngine()

    def Evaluate(self, request, context):
        user = {
            "age": request.age,
            "membership": request.membership,
            "region": request.region,
            "base_price": request.base_price
        }
        
        result = self.engine.run(user)
        
        return rule_engine_pb2.RuleResponse(
            message=result["message"],
            final_price=result["final_price"]
        )

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    rule_engine_pb2_grpc.add_RuleEngineServiceServicer_to_server(RuleEngineService(), server)
    server.add_insecure_port('[::]:50051')
    
    print("RuleEngine gRPC Server is running on port 50051...")
    
    server.start()
    server.wait_for_termination()

if __name__ == "__main__":
    serve()