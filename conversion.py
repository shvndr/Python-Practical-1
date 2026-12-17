Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> val = float(input("Enter the size in Bytes: "))
Enter the size in Bytes: 20
>>> mb = val / (1024**2)
>>> gb = val / (1024**3)
>>> tb = val / (1024**4)
>>> mb
1.9073486328125e-05
>>> gb
1.862645149230957e-08
>>> tb
1.8189894035458565e-11
