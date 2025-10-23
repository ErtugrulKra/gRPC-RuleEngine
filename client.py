import grpc
import rule_engine_pb2
import rule_engine_pb2_grpc

users = [
    {"age": 25, "membership": "gold", "region": "EU", "base_price": 100},
    {"age": 17, "membership": "gold", "region": "US", "base_price": 120},
    {"age": 30, "membership": "silver", "region": "EU", "base_price": 80},
    {"age": 22, "membership": "silver", "region": "US", "base_price": 90},
    {"age": 16, "membership": "gold", "region": "EU", "base_price": 150},
    {"age": 45, "membership": "platinum", "region": "EU", "base_price": 200}
]

def run():
    with grpc.insecure_channel('localhost:50051') as channel:
        stub = rule_engine_pb2_grpc.RuleEngineServiceStub(channel)

        for u in users:
            req = rule_engine_pb2.UserRequest(
                age=u["age"],
                membership=u["membership"],
                region=u["region"],
                base_price=u["base_price"]
            )
            resp = stub.Evaluate(req)
            print(f"User: {u}")
            print(f"  → Message: {resp.message}, Final Price: ${resp.final_price:.2f}\n")

if __name__ == "__main__":
    run()