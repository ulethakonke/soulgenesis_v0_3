import argparse

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", required=True, choices=["demo_known_rule", "train_rule", "demo_learned_rule"])
    parser.add_argument("--size", type=int, default=32)
    parser.add_argument("--steps", type=int, default=64)
    parser.add_argument("--density", type=float, default=0.5)
    parser.add_argument("--epochs", type=int, default=10)
    parser.add_argument("--batch", type=int, default=32)
    parser.add_argument("--lr", type=float, default=0.001)
    parser.add_argument("--weights", type=str, default=None)
    args = parser.parse_args()

    if args.mode == "demo_known_rule":
        print("Running demo with known CA rule...")
    elif args.mode == "train_rule":
        print("Training model to learn CA rule...")
    elif args.mode == "demo_learned_rule":
        print("Running demo with learned CA rule...")

if __name__ == "__main__":
    main()
