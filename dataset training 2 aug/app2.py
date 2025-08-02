import pandas as pd  

# Load the prompts dataset from CSV
def load_prompts(csv_file="rotten_tomatoes.csv"):
    return pd.read_csv(csv_file)

# Function to search for relevant prompt
def find_prompt(df, user_input):
    user_input = user_input.lower()
    # Filter rows where the user_input matches part of 'act' or 'prompt'
    matches = df[df['act'].str.lower().str.contains(user_input) | df['prompt'].str.lower().str.contains(user_input)]
    return matches

# Main function
def chatgpt_prompt_tester():
    df = load_prompts()

    while True:
        print("\n🔍 Type what you want ChatGPT to do (or type 'exit' to quit):")
        user_input = input(">> ").strip()

        if user_input.lower() == 'exit':
            print("👋 Exiting tester.")
            break

        results = find_prompt(df, user_input)

        if not results.empty:
            print("\n✅ Matching prompt found:")
            print("🧠 Role:", results.iloc[0]['act'])
            print("📜 Prompt:", results.iloc[0]['prompt'])
        else:
            print("❌ No prompt found matching your input.")

# Run the tester
chatgpt_prompt_tester()
z