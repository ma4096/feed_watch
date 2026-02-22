from ollama_interface import OllamaInterface
from rss_feeder import PreRSSFeeder

class FeedWatch:

    def __init__(self,
            topic,
            feeds=[
                "https://feeds.bbci.co.uk/news/rss.xml"
            ]
        ):

        self.topic = topic
        sp = f"""You are a news reporter and have to filter out relevant notifications. Does the notification passed after the output specification contain indicates that the following happened: {topic}
        
        Answer with a "1" if that is the case, otherwise "0". Do not output any other tokens."""

        self.oi = OllamaInterface(system_prompt=sp)

        self.feeds = [PreRSSFeeder(feed) for feed in feeds]

    def lookup(self):
        positives = []

        for feed in self.feeds:
            raw_news = feed.get_only_new_news()
            print("Now checking", len(raw_news), "new news from", feed.title, f"({feed.feed})")
            for i, news in enumerate(feed.get_feed_contents(raw_news)):
                print(news)
                decision_raw = self.oi.ask(news["content"])["message"]["content"]
                decision = bool(int(decision_raw))
                print(i+1, decision_raw, decision)
                if decision:
                    print("Detected true for", self.topic)
                    positives.append(news)
        return positives