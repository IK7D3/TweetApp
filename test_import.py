print("--- Start Import Test ---")
try:
    from langchain_cohere import ChatCohere
    print("SUCCESS: 'ChatCohere' imported successfully!")
    print("Object reference:", ChatCohere)

except ModuleNotFoundError as e:
    print(f"FAILURE: Caught ModuleNotFoundError: {e}")
except ImportError as e:
    print(f"FAILURE: Caught ImportError: {e}")
except Exception as e:
    print(f"FAILURE: An unexpected error occurred: {e}")

print("--- End Import Test ---")