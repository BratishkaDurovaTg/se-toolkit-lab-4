from app.models.interaction import InteractionLog
from app.routers.interactions import _filter_by_item_id


def _make_log(id: int, learner_id: int, item_id: int) -> InteractionLog:
    return InteractionLog(id=id, learner_id=learner_id, item_id=item_id, kind="attempt")


def test_filter_returns_all_matches_for_same_item_id() -> None:
    interactions = [_make_log(1, 1, 7), _make_log(2, 2, 7), _make_log(3, 3, 8)]
    result = _filter_by_item_id(interactions, 7)
    assert [item.id for item in result] == [1, 2]


def test_filter_excludes_items_even_when_learner_matches() -> None:
    interactions = [_make_log(1, 5, 10), _make_log(2, 5, 11)]
    result = _filter_by_item_id(interactions, 11)
    assert len(result) == 1
    assert result[0].id == 2


def test_filter_supports_zero_item_id_boundary() -> None:
    interactions = [_make_log(1, 1, 0), _make_log(2, 2, 1)]
    result = _filter_by_item_id(interactions, 0)
    assert len(result) == 1
    assert result[0].id == 1
