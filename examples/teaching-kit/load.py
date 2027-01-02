"""Loads a kit by its folder name, so each kit can keep simple file names such as layer1_base.py without clashing with the others. Each kit begins at its _start.py.

    from load import load
    kit = load("which-treatment")          # then kit.layer1_base, kit.screen.card ...
"""
import importlib, importlib.util, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
if str(HERE.parents[1]) not in sys.path: sys.path.insert(0, str(HERE.parents[1]))      # so that `cdss` is found

def load(folder):
    name = "kit_" + folder.replace("-", "_")
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, HERE / folder / "_start.py", submodule_search_locations=[str(HERE / folder)])
        m = sys.modules[name] = importlib.util.module_from_spec(spec)
        try: spec.loader.exec_module(m)
        except BaseException: sys.modules.pop(name, None); raise
    return sys.modules[name]
