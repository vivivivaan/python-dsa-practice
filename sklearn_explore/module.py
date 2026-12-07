import inspect
from collections.abc import Callable
from typing import Any


class Explore:
    def __init__(self, target: Any):
        self.target = target

    def get_all_names(self) -> list[str]:
        return dir(self.target)

    def get_public_names(self) -> list[str]:
        return [n for n in self.get_all_names() if not n.startswith("_")]

    def _filter(self, predicate: Callable[[Any], bool]) -> list[str]:
        result: list[str] = []
        for i in self.get_public_names():
            try:
                if predicate(getattr(self.target, i)):
                    result.append(i)
            except (AttributeError, ImportError) as e:
                print(f"Skipped {i}: {e}")
        return result

    @staticmethod
    def _print_section(title: str, items: list[str]) -> None:
        print(f"\n{title}:\n")
        print(*items, sep="\n")

    def get_classes(self) -> list[str]:
        return self._filter(inspect.isclass)

    def get_functions(self) -> list[str]:
        return self._filter(inspect.isroutine)

    # The module's official public names, if it defines __all__
    def get_declared_apis(self) -> list[str] | None:
        return getattr(self.target, "__all__", None)

    def print_all_names(self):
        self._print_section("All names", self.get_all_names())

    def print_public_names(self):
        self._print_section("All Public Names", self.get_public_names())

    def print_classes(self):
        self._print_section("All classes", self.get_classes())

    def print_functions(self):
        self._print_section("All function names", self.get_functions())

    def print_declared_apis(self):
        api = self.get_declared_apis()
        if api is None:
            print("\nThis module does not define __all__\n")
        else:
            self._print_section("All declared APIs are", api)
