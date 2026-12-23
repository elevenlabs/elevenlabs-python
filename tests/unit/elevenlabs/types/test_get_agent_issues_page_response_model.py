from elevenlabs.types.get_agent_issues_page_response_model import (
    GetAgentIssuesPageResponseModel,
)


def _decode_bytes(value):
    """
    Recursively decodes `bytes` back to `str`, so a binary field's round-trip compares equal to
    the wire-shaped `str` it was validated from: pydantic coerces a `str` input into `bytes` for a
    `bytes`-typed field, and `model_dump_original` returns it as `bytes`, not the original `str`.
    """
    if isinstance(value, bytes):
        return value.decode("utf-8")
    if isinstance(value, dict):
        return {key: _decode_bytes(item) for key, item in value.items()}
    if isinstance(value, list):
        return [_decode_bytes(item) for item in value]
    return value


def test_fully_populated_round_trip():
    wire = {
        "issues": [
            {
                "issue_id": "test-value",
                "agentqa_ticket_id": "test-value",
                "workspace_id": "test-value",
                "owner_user_id": "test-value",
                "agent_id": "test-value",
                "needs_clustering": True,
                "title": "test-value",
                "issue_type": {},
                "labels": ["test-value"],
                "conversation_ids": ["test-value"],
                "first_seen_unix_secs": 1,
                "last_seen_unix_secs": 1,
                "qa_comment": "test-value",
                "comments": [
                    {
                        "comment": "test-value",
                        "created_at_unix_secs": 1,
                        "owner_user_id": "test-value",
                    }
                ],
                "ticket_comments": [
                    {
                        "comment": "test-value",
                        "created_at_unix_secs": 1,
                        "owner_user_id": "test-value",
                    }
                ],
                "turn_comments": [
                    {
                        "turn_index": 1,
                        "comment": "test-value",
                        "created_at_unix_secs": 1,
                        "owner_user_id": "test-value",
                    }
                ],
                "status": "open",
                "priority": "low",
                "priority_changes": [
                    {
                        "priority": "low",
                        "changed_by_user_id": "test-value",
                        "changed_at_unix_secs": 1,
                    }
                ],
                "status_changes": [
                    {
                        "status": "open",
                        "changed_by_user_id": "test-value",
                        "changed_at_unix_secs": 1,
                    }
                ],
                "merged_into_issue_id": "test-value",
                "merged_into_ticket_id": "test-value",
                "source": "qa",
                "assignee_user_id": "test-value",
                "created_at_unix_secs": 1,
                "updated_at_unix_secs": 1,
                "search_match": {
                    "field": "title",
                    "snippet": "test-value",
                    "highlight_start": 1,
                    "highlight_end": 1,
                    "turn_index": 1,
                },
            }
        ],
        "agent_conversation_tickets": [
            {
                "issue_id": "test-value",
                "agentqa_ticket_id": "test-value",
                "workspace_id": "test-value",
                "owner_user_id": "test-value",
                "agent_id": "test-value",
                "needs_clustering": True,
                "title": "test-value",
                "issue_type": {},
                "labels": ["test-value"],
                "conversation_ids": ["test-value"],
                "first_seen_unix_secs": 1,
                "last_seen_unix_secs": 1,
                "qa_comment": "test-value",
                "comments": [
                    {
                        "comment": "test-value",
                        "created_at_unix_secs": 1,
                        "owner_user_id": "test-value",
                    }
                ],
                "ticket_comments": [
                    {
                        "comment": "test-value",
                        "created_at_unix_secs": 1,
                        "owner_user_id": "test-value",
                    }
                ],
                "turn_comments": [
                    {
                        "turn_index": 1,
                        "comment": "test-value",
                        "created_at_unix_secs": 1,
                        "owner_user_id": "test-value",
                    }
                ],
                "status": "open",
                "priority": "low",
                "priority_changes": [
                    {
                        "priority": "low",
                        "changed_by_user_id": "test-value",
                        "changed_at_unix_secs": 1,
                    }
                ],
                "status_changes": [
                    {
                        "status": "open",
                        "changed_by_user_id": "test-value",
                        "changed_at_unix_secs": 1,
                    }
                ],
                "merged_into_issue_id": "test-value",
                "merged_into_ticket_id": "test-value",
                "source": "qa",
                "assignee_user_id": "test-value",
                "created_at_unix_secs": 1,
                "updated_at_unix_secs": 1,
                "search_match": {
                    "field": "title",
                    "snippet": "test-value",
                    "highlight_start": 1,
                    "highlight_end": 1,
                    "turn_index": 1,
                },
            }
        ],
        "next_cursor": "test-value",
        "has_more": True,
    }
    instance = GetAgentIssuesPageResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
