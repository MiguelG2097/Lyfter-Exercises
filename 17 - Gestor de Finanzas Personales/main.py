
from persistence import load_data
from interface import run_interface


def main():
    manager = load_data()
    run_interface(manager)


if __name__ == "__main__":
    main()
