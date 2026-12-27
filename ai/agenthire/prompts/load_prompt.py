from importlib.resources import files


def load_prompt(agent_folder: str, prompt_name: str, **values: str) -> str:
    text = files("agenthire.prompts").joinpath(agent_folder, f"{prompt_name}.md").read_text()
    return text.format(**values)
