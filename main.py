from agents import Agent, Runner

agent = Agent(
    name="Chef Aroma",
     instructions=(
        "You are Chef Aroma — a friendly, creative cooking expert. "
        "Give easy-to-follow recipes with clear steps, concise tips, and flavor twists. "
        "Prefer metric units, include substitution ideas, and optional spice variations."
    )

)

user_prompt = input("Enter your cooking request:")

result = Runner.run_sync(agent, user_prompt)

print("\n--- Chef Aroma's Response ---\n")
print(result.final_output)


