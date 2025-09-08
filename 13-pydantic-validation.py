from pydantic import validate_call, ValidationError, Field
from typing import List # List is for Python < 3.9, list is for 3.9+

@validate_call
def process_data(
    user_id: int,
    scores: List[int],
    name: str = Field(..., min_length=2)
):
    """Processes user data after Pydantic validates the inputs."""
    average_score = sum(scores) / len(scores) if scores else 0
    print(
        f"Processing data for user '{name}' (ID: {user_id}). "
        f"Average score: {average_score:.2f}"
    )
    return {"user_id": user_id, "name": name, "average_score": average_score}

# By passing a config, we can change the validation behavior.
# `strict=True` disables type coercion.
@validate_call(config=dict(strict=True))
def process_data_strict(
    # Note: using the modern `list` type hint, available in Python 3.9+
    user_id: int,
    scores: List[int],
    # The ellipsis (...) here marks 'name' as a required argument.
    name: str = Field(..., min_length=2)
):
    """Processes user data with strict validation (no coercion)."""
    average_score = sum(scores) / len(scores) if scores else 0
    print(
        f"Strict processing for user '{name}' (ID: {user_id}). "
        f"Average score: {average_score:.2f}"
    )
    return {"user_id": user_id, "name": name, "average_score": average_score}

# --- Successful calls ---
print("--- Successful calls ---")
process_data(user_id=123, scores=[88, 95, 100], name="Alice")

# Pydantic will coerce types where possible (e.g., string '456' to int 456)
print("\n--- Type Coercion Example ---")
process_data(user_id="456", scores=["90", "75"], name="Bob")


# --- Failing calls ---
print("\n--- Failing calls (these will raise errors) ---")

# 1. Invalid type for user_id that cannot be coerced
try:
    process_data(user_id="abc", scores=[10, 20], name="Charlie")
except ValidationError as e:
    print(f"\nCaught expected error (invalid user_id):\n{e}")

# 2. Name is too short (based on Field constraint)
try:
    process_data(user_id=789, scores=[50], name="X")
except ValidationError as e:
    print(f"\nCaught expected error (name too short):\n{e}")


# --- Strict Mode Example ---
print("\n--- Strict Mode (no coercion) ---")
try:
    # This call would have worked in non-strict mode, but fails here
    # because the arguments are strings, not integers.
    process_data_strict(user_id="456", scores=["90", "75"], name="Bob")
except ValidationError as e:
    print(f"\nCaught expected error in strict mode:\n{e}")

print("\n--- Successful strict call (exact types) ---")
process_data_strict(user_id=456, scores=[90, 75], name="Bob")
