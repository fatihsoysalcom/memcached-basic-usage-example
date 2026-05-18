import memcache
import time

# Configuration for Memcached server
# Replace with your Memcached server IP and port if not running locally
MEMCACHED_SERVERS = ['127.0.0.1:11211']

# Initialize Memcached client
# The 'debug=0' argument disables verbose output
client = memcache.Client(MEMCACHED_SERVERS, debug=0)

print("--- Memcached Basic Usage Example ---")

# --- Setting a key-value pair ---
key_to_set = 'my_app_setting'
value_to_set = 'enabled'

print(f"Setting key '{key_to_set}' with value '{value_to_set}'...")
# The set() method stores a key-value pair in Memcached.
# It returns True on success, False on failure.
if client.set(key_to_set, value_to_set):
    print("Successfully set the key.")
else:
    print("Failed to set the key. Is Memcached running?")

print("\n")

# --- Getting a value by key ---
print(f"Getting value for key '{key_to_set}'...")
# The get() method retrieves the value associated with a given key.
# It returns the value if found, or None if the key does not exist.
retrieved_value = client.get(key_to_set)

if retrieved_value is not None:
    print(f"Retrieved value: {retrieved_value.decode('utf-8')}") # Decode bytes to string
else:
    print(f"Key '{key_to_set}' not found.")

print("\n")

# --- Demonstrating expiration (TTL) ---
key_with_ttl = 'temporary_data'
value_for_ttl = 'this will expire'

# Set a key with a Time To Live (TTL) of 5 seconds.
# After 5 seconds, this key will be automatically removed.
print(f"Setting key '{key_with_ttl}' with value '{value_for_ttl}' and a TTL of 5 seconds...")
if client.set(key_with_ttl, value_for_ttl, time=5):
    print("Successfully set the key with TTL.")
else:
    print("Failed to set the key with TTL.")

print("Waiting for 6 seconds to demonstrate expiration...")
time.sleep(6)

print(f"Attempting to retrieve key '{key_with_ttl}' after expiration...")
expired_value = client.get(key_with_ttl)

if expired_value is not None:
    print(f"Retrieved value: {expired_value.decode('utf-8')}")
else:
    # This is the expected outcome after the TTL expires.
    print(f"Key '{key_with_ttl}' not found (as expected due to TTL).")

print("\n")

# --- Deleting a key ---
key_to_delete = 'data_to_remove'
value_to_delete = 'delete_me'

print(f"Setting key '{key_to_delete}' with value '{value_to_delete}' for deletion...")
client.set(key_to_delete, value_to_delete)

print(f"Deleting key '{key_to_delete}'...")
# The delete() method removes a key-value pair from Memcached.
# It returns True if the key was found and deleted, False otherwise.
if client.delete(key_to_delete):
    print("Successfully deleted the key.")
else:
    print("Key not found or could not be deleted.")

print(f"Attempting to retrieve key '{key_to_delete}' after deletion...")
deleted_value = client.get(key_to_delete)

if deleted_value is not None:
    print(f"Retrieved value: {deleted_value.decode('utf-8')}")
else:
    print(f"Key '{key_to_delete}' not found (as expected after deletion).")

print("\n--- Example finished ---")
