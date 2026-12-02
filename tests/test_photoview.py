import pytest
import mobile.photoview as mod

CASES = [
    ("pvw_image_space", (1,)),
    ("pvw_close_by_zoom", (1,)),
    ("pvw_double_tap_anchor", (1,)),
    ("pvw_decode_cache", (1,)),
    ("pvw_back_anchor", (1,)),
    ("pvw_edge_elastic", (1,)),
    ("load_photoview", (1,)),
    ("build_photoview", (1,)),
    ("render_photoview", (1,)),
    ("validate_photoview", (1,)),
    ("metrics_photoview", (1,)),
    ("audit_photoview", (1,)),
    ("fallback_photoview", (1,)),
    ("determinism_photoview", (1,)),
    ("replay_photoview", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
