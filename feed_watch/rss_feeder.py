import feedparser
import hashlib
import os
import re

class PreRSSFeeder:
    def __init__(self, url, keywords=[]):
        self.feed = url

        self.keywords = []

        self.history = [] # list of guid

        fname = hashlib.sha256()
        fname.update(url.encode('utf-8'))
        fname = fname.hexdigest()
        print(fname)
        self.cache_file = os.path.join(
            os.path.dirname(__file__), 
            "feed_cache", 
            fname + ".txt"
        )

        if os.path.exists(self.cache_file):
            with open(self.cache_file, "r") as file:
                self.history = [x.strip() for x in file.readlines()]

    def get_all_news(self):
        blog = feedparser.parse(self.feed)
        self.title = blog.channel.title

        #print(blog.feed.title)
        #print(len(blog.entries))

        return blog.entries

    def get_only_new_news(self):
        news = self.get_all_news()

        new_news = []
        for new in news:
            if new.guid not in self.history:
                new_news.append(new)

        # clean up history
        # elements that no longer exist in the message get deleted
        new_guids = [new.guid for new in news]
        old_history = self.history
        for guid in old_history:
            if guid not in new_guids:
                self.history.remove(guid)
        print("Removed", len(old_history) - len(self.history), "elements from the history")

        for new in new_news:
            #print(new)
            self.history.append(new.guid)

        # write cache
        with open(self.cache_file, "w") as file:
            file.writelines("\n".join(self.history))

        return new_news

    def get_element_contents(self, news):
        # one news instance to str
        # test "title", "description", "content"
        content = ""
        fields = ["title", "description", "content:encoded"]
        for field in fields:
            if hasattr(news, field):
                #print(getattr(news, field))
                content += self.filter(getattr(news, field)) + "\n"
        return content

    def get_feed_contents(self, news_list):
        return [{"content": self.get_element_contents(n), "link": n.link} for n in news_list]
                
    def filter(self, s):
        return re.sub(r'<[^>]*>', '', s)

if __name__=="__main__":
    prf = PreRSSFeeder("https://feeds.bbci.co.uk/news/rss.xml")

    #print(prf.get_only_new_news())
    #print(prf.get_only_new_news())
    news = prf.get_only_new_news()
    print(prf.get_feed_contents(news))