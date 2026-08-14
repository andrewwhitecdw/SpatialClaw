from spatial_agent.tools.base import _deployment_to_tool


def test_deployment_to_tool_spatial_prefix():
    assert _deployment_to_tool("spatial_Reconstruct") == "Reconstruct"


def test_deployment_to_tool_bare_prefix_returns_none():
    assert _deployment_to_tool("spatial_") is None


def test_deployment_to_tool_no_prefix_returns_name():
    assert _deployment_to_tool("Reconstruct") == "Reconstruct"


