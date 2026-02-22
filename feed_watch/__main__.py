from feed_watch import FeedWatch
from alert import Alert

import os
import time
import sys
import json
import argparse
from PyQt5.QtWidgets import QApplication

def main():

    parser = argparse.ArgumentParser(
        prog="FeedWatch",
        description="Let a local Mistral AI running on ollama search RSS feeds for a certain topic periodically and alert you on positives"
    )
    parser.add_argument("-c", "--config", default="config.json", help="Config json file detailing topic and feeds")

    args = parser.parse_args()
    print("Loading from config:", args.config)
    with open(os.path.join(os.path.dirname(__file__), "config", args.config), "r") as file:
        config = json.load(file)
        print(config)

    topic = config["topic"]
    topic_announce = f"Topic '{topic}'"

    fw = FeedWatch(
        topic=config["topic"], 
        feeds=config["feeds"]
    )

    print(f"Starting to look for {topic_announce}")

    while True:
        now = time.gmtime()

        print(f"{now.tm_hour}:{now.tm_min:2d} ::")

        positives = fw.lookup()

        if len(positives) > 0:
            print(f"Matches found for topic '{topic}'!")
            print(positives)

            # show qt window            
            app = QApplication(sys.argv)
            window = Alert(positives)
            window.show()
            sys.exit(app.exec_())
            break

        else:
            print(f"No matches for topic '{topic}' for now.")

        print(f"Now waiting for {config['wait']}min (started {time.time()})")
        time.sleep(int(config["wait"])*60) # wait for 15 minutes
        
    print("Terminated the subscription.")

if __name__=="__main__":
    main()