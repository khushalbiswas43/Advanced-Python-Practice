names = ["JOHN", "JANE", "DOE"]

cleaned_data = [name.strip().lower() for name in names] # "JOHN".strip().lower() -> "john"

print(cleaned_data) # ['john', 'jane', 'doe']