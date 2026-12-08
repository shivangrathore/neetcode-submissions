class Twitter:
    def __init__(self):
        self.timestamp = 0
        self.tweets = defaultdict(list) # userId: List[Tuple[timestamp, tweetId]] 
        self.followees = defaultdict(set) # userId: Set[userId]

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.timestamp += 1
        heapq.heappush(self.tweets[userId], (self.timestamp, tweetId))

    def follow(self, followerId: int, followeeId: int) -> None:
        if followeeId != followerId:
            self.followees[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.followees[followerId].discard(followeeId)

    def getNewsFeed(self, userId: int) -> List[int]:
        feed = []
        followees = self.followees[userId] | {userId}
        for followee in followees:
            for tweet in self.tweets[followee]:
                heapq.heappush(feed, tweet)

                if len(feed) > 10:
                    heapq.heappop(feed)

        ret = []
        for _ in range(len(feed)):
            ret.append(heapq.heappop(feed)[1])
        ret.reverse()
        return ret


