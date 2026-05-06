def simple_chatbot(user_query):

    query = user_query.lower()

    if "total revenue" in query:
        return (
            "Microsoft 2023 Revenue: $211.9B\n"
            "Apple 2023 Revenue: $383.3B\n"
            "Tesla 2023 Revenue: $96.7B"
        )

    elif "net income" in query:
        return (
            "Microsoft maintained strong net income growth.\n"
            "Apple showed stable profitability.\n"
            "Tesla experienced major net income growth over the last 3 years."
        )

    elif "total assets" in query:
        return (
            "Microsoft Total Assets 2023: $411.9B\n"
            "Apple Total Assets 2023: $352.5B\n"
            "Tesla Total Assets 2023: $106.6B"
        )

    elif "cash flow" in query:
        return (
            "All three companies maintained positive operating cash flow in 2023."
        )

    elif "best performing company" in query:
        return (
            "Apple generated the highest revenue, while Microsoft showed strong profitability and Tesla showed rapid growth."
        )

    else:
        return (
            "Sorry, I can only answer predefined financial queries."
        )


print("=== Financial Analysis Chatbot ===")
print("Type 'exit' to quit.\n")

while True:

    user_input = input("Ask a financial question: ")

    if user_input.lower() == "exit":
        print("Chatbot session ended.")
        break

    response = simple_chatbot(user_input)

    print("\nBot:", response)
    print()