"""Upstream SWE-bench batch runner, except the agent class is taken from `agent.agent_class` (progress bar kept).

Thin wrapper: CLI, parallelism and resume all come from the upstream script, which builds agents through its
module-level `ProgressTrackingAgent` name. We swap that name for a factory.
"""

from minisweagent.agents import get_agent_class
from minisweagent.run.benchmarks import swebench
from minisweagent.run.benchmarks.utils.common import ProgressTrackingAgent


def make_agent(*args, agent_class: str = "default", **kwargs):
    cls = get_agent_class(agent_class)
    tracked = type(f"ProgressTracking{cls.__name__}", (ProgressTrackingAgent, cls), {"__module__": cls.__module__})
    return tracked(*args, **kwargs)


swebench.ProgressTrackingAgent = make_agent
app = swebench.app

if __name__ == "__main__":
    app()
