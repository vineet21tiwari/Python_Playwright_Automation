# scope : it determines how frequently a fixture is created.
# it will help us to control the behaviour
from pygments.lexers import python

from fileHandling.filehandling import file

# scope               fixture creation
# function(default)   once per test function
# class               once per test class
# module              once per python test file
# package             once per applicable package
# session             once per pytest execution session