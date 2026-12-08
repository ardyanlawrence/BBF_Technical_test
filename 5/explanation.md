The issue is caused by late binding closures in python.
every lambda references the loop variable n, which holds its final value "bob" by the time the functions are called.

Fixing :
binding n as a default argument in the lambda
