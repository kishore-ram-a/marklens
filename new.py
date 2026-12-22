import sys
from src.logger import logging
from src.exception import CustomException

def main():
    logging.info("Smoke test started: logger is working.")

    try:
        x = 10 / 0
    except Exception as e:
        logging.error("Caught expected test error, raising CustomException.")
        raise CustomException(e, sys)

if __name__ == "__main__":
    main()
