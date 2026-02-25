# SOP: State Tracking (Anti-Duplication)

## Goal
Ensure the system never posts the same Instagram reel/post to X twice.

## Inputs
- `post_id` (string): The unique shortcode of the fetched Instagram post.

## Outputs
- `is_new` (bool): True if the post has not been published yet.

## Tool Logic (`tools/state_manager.py`)
1. Open `.tmp/posted_history.json`. (If it doesn't exist, create it with `{"posted_ids": []}`).
2. Check if `post_id` is in the `posted_ids` list.
3. If True, return `is_new = False` (Abort run).
4. If False, return `is_new = True` (Proceed with publishing).
5. **Post-Publishing:** Once the X API confirms success, append `post_id` to the list and save the JSON.

## Edge Cases & Handlers
- **Corrupted State File:** If JSON is invalid, backup the file to `.tmp/posted_history.corrupted` and start fresh. Log a warning.
