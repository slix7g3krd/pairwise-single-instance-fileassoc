import pytest
import desktop.singleinst as mod

CASES = [
    ("sif_instance_lock", (1,)),
    ("sif_window_front", (1,)),
    ("sif_drop_argv", (1,)),
    ("sif_assoc_check", (1,)),
    ("sif_tab_append", (1,)),
    ("sif_path_parse", (1,)),
    ("load_singleinst", (1,)),
    ("build_singleinst", (1,)),
    ("render_singleinst", (1,)),
    ("validate_singleinst", (1,)),
    ("metrics_singleinst", (1,)),
    ("audit_singleinst", (1,)),
    ("fallback_singleinst", (1,)),
    ("determinism_singleinst", (1,)),
    ("replay_singleinst", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
