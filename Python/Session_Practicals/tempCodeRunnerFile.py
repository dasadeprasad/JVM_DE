import logging

logging.basicConfig(filename="app.log" ,
                    level=logging.INFO)
marks=int(input("enter your marks:"))

if marks>=40:
        logging.info("student passed")
        print("Passed")
else:
        logging.warning("student failed")
        print("Failed")