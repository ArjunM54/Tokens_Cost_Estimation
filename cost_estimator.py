import tiktoken

encoding = tiktoken.get_encoding("o200k_base")

text = input("\nEnter text: ")

Input_token = encoding.encode(text)

count = len(Input_token)

print("\n----- token estimator -----")

print("\nText: ",text)

print("\nTokens: ",Input_token)

print("\nCount: ",count)

print("\n----- Api pricing -----")

#input price for the 1m tokens E.g: $0.50 
Input_price = float(input("Enter the price per 1M input tokens: "))

#output price for the 1m tokens Eg: $2.00 note output token are always high then input.
Output_price = float(input("Enter the price per 1M output tokens:"))

Output_token = int(input("Enter the max_output token: "))

#total_price = Input_price + Output_price

#input cost is measured by the input tokens per million and input price. 
Input_cost = (count / 1_000_000) * Input_price

#model response token and output price
Output_cost = (Output_token / 1_000_000) * Output_price

#total usage cost for the api.
total_cost = Input_cost + Output_cost

print("----- Cost Estimator -----")

print("\nTotal token: ", count + Output_token)

print("\nInput price in $: ",Input_price)
print("Output price in $: ",Output_price)

print(f"\nInput cost: {Input_cost:.8f}$")
print(f"Output_cost: {Output_cost:.8f}$")

print(f"\nTotal cost: {total_cost:.8f}$")
