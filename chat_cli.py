import argparse
import os
from groq import Groq
from colorama import init, Fore, Style

init(autoreset=True)

def parse_args():
    parser = argparse.ArgumentParser(description="Groq Chat Terminal Client")
    parser.add_argument(
        "--model",
        default="llama-3.1-8b-instant",
        help="Model name (default: --model llama-3.1-8b-instant)",
    )
    parser.add_argument(
        "--system",
        default="You are a helpful assistant.",
        help="System prompt",
    )
    parser.add_argument(
        "--api-key",
        default=None,
        help="Groq API key (or set GROQ_API_KEY env var)",
    )
    return parser.parse_args()

def main():
    args = parse_args()

    api_key = args.api_key or os.getenv("GROQ_API_KEY")
    if not api_key:
        print("ERROR: Provide API key via --api-key or GROQ_API_KEY env var.")
        return

    client = Groq(api_key=api_key)

    messages = [
        {"role": "system", "content": args.system}
    ]

    print(Fore.CYAN + "Groq Chat Client. Type 'exit' to quit.\n")

    while True:
        try:
            user_input = input(Fore.GREEN + "You: " + Style.RESET_ALL)
        except (EOFError, KeyboardInterrupt):
            print("\nExiting.")
            break

        if user_input.strip().lower() == "exit":
            break

        messages.append({"role": "user", "content": user_input})

        print(Fore.MAGENTA + "Assistant: " + Style.RESET_ALL, end="", flush=True)

        stream = client.chat.completions.create(
            model=args.model,
            messages=messages,
            stream=True,
        )

        full_reply = ""

        for chunk in stream:
            delta = chunk.choices[0].delta
            if delta and delta.content:
                text = delta.content
                full_reply += text
                print(Fore.MAGENTA + text + Style.RESET_ALL, end="", flush=True)

        print()
        messages.append({"role": "assistant", "content": full_reply})

if __name__ == "__main__":
    main()
