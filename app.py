from groq import generate

def essay():
    print("==================AI Essay Writing Assistant=================")
    topic = input("Please give me the topic of your essay: ")
    essaytype = input("Please tell me what type of essay you are writing e.g. Analytical: ")
    length = ["300 words", "900 words", "1200 words", "2000 words"]
    print("Please select essay word count:")
    for i, l in enumerate(length, 1):
        print(f"{i}) {l}")
    
    try:
        idx = int(input(">"))
        l = length[idx - 1] if 1 <= idx <= len(length) else "300 words"
    except ValueError:
        print("Please enter a valid choice: ")
        length = "300 words"

    targetaudience = input("Please tell me your target audience (e.g. Student): ")
    return {"Topic" : topic, "Essay Type" : essaytype, "Length" : length, "Target Audience" : targetaudience}

def generatess(essay):
    try:
        temp = float(input("Please enter a valid temperature: 0.1 (structured) - 0.9 (creative): "))
    except ValueError:
        temp = 0.3

    intro = f"Write an intro on {essay['Topic']}, for a target audience of {essay['Target Audience']}, with a length of {essay['Length']} and an essay type of {essay['Essay Type']}"
    func = generate(intro, temperature = temp, max_tokens = 1010)
    print("\nGenerated Intro:\n\n",func)

    choice = int(input("Would you like the essay to be written as a\n1. Full draft\n2. Step by Step"))

    if choice == 1:
        var = f"Write a full body for an essay on {essay['Topic']} with the stance of {essay['Target Audience']}"

        funcs = generate(var, temperature = temp, max_tokens = 1010)
        print("Full body essay:",funcs)
    else:
        var = f"Write a step by step argument for an essay on {essay['topic']} with the stance of {essay['targetaudience']}"

        funcs = generate(var, temperature = temp, max_tokens = 1010)
        print("Step by step essay:",funcs)

    c = f"Write a conclusion for an {essay['Essay Type']} essay about {essay['Topic']} with the stance of {essay['Target Audience']}."

    varsit = generate(c, temperature = temp, max_tokens = 1010)
    print("Generated conclusion:",varsit)

def feed():
    rating = int(input("Please enter a rating from 1 - 5:"))
    if rating < 4:
        feedback = input("Please provide feedback: ")
        print(f"\nThanks for your feedback: {feedback}")

    else:
        print("Glad we could help you out!")

def main():
    print("Welcome to the AI essay writing assistant!")
    one = essay()
    generatess(one)
    feedback()

main()