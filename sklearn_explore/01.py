import pkgutil

import sklearn

for m in sorted(pkgutil.iter_modules(sklearn.__path__), key=lambda x: x.name):
    print(m.name)