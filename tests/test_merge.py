
def test_imports():
    import iottms_pipeline.logging_utils as lu
    import iottms_pipeline.config as cfg
    assert callable(lu.get_logger)
    assert hasattr(cfg, "AppCfg")
