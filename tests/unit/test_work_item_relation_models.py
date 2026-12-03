"""Parsing of the work item relations response (no server needed)."""

from plane.models.work_items import WorkItemRelation, WorkItemRelationResponse


def test_relations_response_accepts_related_work_item_objects() -> None:
    """Plane returns each related work item as an object, not a bare id."""
    response = WorkItemRelationResponse.model_validate(
        {
            "blocking": [],
            "blocked_by": [
                {
                    "id": "54fac4c0-4100-4f10-b828-c82657744e3d",
                    "project_id": "cd5a936c-a2f4-410f-a365-27997dec4493",
                    "sequence_id": 11,
                    "relation_type": "blocked_by",
                    "name": "Blocker",
                    "state_id": "45343401-5976-47fb-9aa7-32d69f3cc0b3",
                    "priority": "none",
                }
            ],
            "duplicate": [],
            "relates_to": [],
            "start_after": [],
            "start_before": [],
            "finish_after": [],
            "finish_before": [],
        }
    )

    blocker = response.blocked_by[0]
    assert isinstance(blocker, WorkItemRelation)
    assert blocker.id == "54fac4c0-4100-4f10-b828-c82657744e3d"
    assert blocker.sequence_id == 11
    assert response.blocking == []


def test_relations_response_still_accepts_bare_ids() -> None:
    """Servers that return bare work item ids keep working."""
    response = WorkItemRelationResponse.model_validate(
        {"blocking": ["8f977b0d-a228-4bcf-8cb8-b8d0ad0d8185"], "blocked_by": []}
    )

    assert response.blocking == ["8f977b0d-a228-4bcf-8cb8-b8d0ad0d8185"]


def test_relations_response_defaults_missing_relation_types_to_empty() -> None:
    response = WorkItemRelationResponse.model_validate({})

    assert response.blocked_by == []
    assert response.finish_before == []
