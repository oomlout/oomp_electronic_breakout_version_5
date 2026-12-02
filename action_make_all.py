from contextlib import chdir
from pathlib import Path

def main(**kwargs):
    kwargs["run_oomp_populate"] = True

    kwargs["run_oomp"] = True

    kwargs["run_action"] = kwargs.get("run_action", False)

    kwargs["run_scad"] = False

    kwargs["run_svg"] = True

    kwargs["generate_stl"] = False

    import working
    with chdir(Path(__file__).resolve().parent):
        working.run(**kwargs)

if __name__ == '__main__':
    kwargs = {}
    main(**kwargs)