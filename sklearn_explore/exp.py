import sklearn.datasets as d
from module import Explore

d_ = Explore(d)

d_.print_all_names()
d_.print_public_names()
d_.print_classes()
d_.print_functions()
d_.print_declared_apis()
