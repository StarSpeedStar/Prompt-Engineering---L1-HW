from genai import generate_response
import config

def L1_HW():
    print("Welcome to my Codingal - Prompt Engineering - L1 HW")

    vague = input("Enter a vague prompt:")
    print("\n AI's response to the vague prompt: ")
    print(generate_response(vague))

    specfic = input("Enter a specific prompt:")
    print("\n AI's response to the specific prompt: ")
    print(generate_response(specfic))

    context = input("Enter a contextual prompt:")
    print("\n AI's response to the contextual prompt: ")
    print(generate_response(context))

if __name__ == "__main__":
    L1_HW()