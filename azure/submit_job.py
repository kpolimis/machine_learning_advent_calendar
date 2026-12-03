
from azureml.core import Workspace, Experiment, ScriptRunConfig, Environment

ws = Workspace.from_config()

env = Environment.from_pip_requirements(
    name="ml-advent-env",
    file_path="../requirements.txt"
)

src = ScriptRunConfig(
    source_directory="../scripts",
    script="train.py",
    environment=env,
)

exp = Experiment(ws, "ml-advent-demo")
run = exp.submit(src)
print(run.get_portal_url())
