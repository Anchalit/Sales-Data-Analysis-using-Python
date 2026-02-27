"""Dependency helper for the sales analytics project."""

REQUIRED_PACKAGES = ("pandas", "matplotlib", "seaborn")


def install_hint() -> str:
    return "pip install " + " ".join(REQUIRED_PACKAGES)


if __name__ == "__main__":
    print("Install required packages with:")
    print(install_hint())
       
