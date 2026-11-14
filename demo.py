# import src.logger
# src.logger.logging.critical("This is a critical message")

##or we can also do like 
# from src.logger import logging (will perform the same thing)




# from src.logger import logging
# logging.debug("This is a debug message.")
# logging.info("This is an info message.")
# logging.warning("This is a warning message.")
# logging.error("This is an error message.")
# logging.critical("This is a critical message.")

# below code is to check the exception config
# from src.logger import logging
# from src.exception import MyException
# import sys

# try:
#     a = 1+'Z'
# except Exception as e:
#     logging.info(e)
#     raise MyException(e, sys) from e


# logger.setLevel() → Decides which messages are allowed to enter the logging system.



# file_handler.setLevel() → Decides which accepted messages are saved to the file.



# console_handler.setLevel() → Decides which accepted messages appear in the terminal.

# Suppose you change:
# logger.setLevel(logging.ERROR)         # 40file_handler.setLevel(logging.DEBUG)   # 10console_handler.setLevel(logging.INFO) # 20



# Now the main logger accepts only ERROR (40) and CRITICAL (50).

# Even though the file handler is set to DEBUG, it cannot save DEBUG messages because the main logger has already rejected them.

from src.pipeline.training_pipeline import TrainPipeline

pipline = TrainPipeline()
pipline.run_pipeline()