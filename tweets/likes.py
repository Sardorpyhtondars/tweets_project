from core.database_setting import execute_query
from auth.login import get_active_user

def like_tweet():
    user = get_active_user()

    if not user:
        print("Login first")
        return

    tweet_id = input("Enter tweet id to like: ")

    query = """
        INSERT INTO likes (user_id, tweet_id)
        VALUES (%s, %s)
    """

    execute_query(query, (user['id'], tweet_id))
    print("Tweet liked")


def unlike_tweet():
    user = get_active_user()

    if not user:
        print("Login first")
        return

    tweet_id = input("Enter tweet id to unlike: ")

    query = """
        DELETE FROM likes
        WHERE user_id = %s AND tweet_id = %s
    """

    execute_query(query, (user['id'], tweet_id))
    print("Like removed")


def show_liked_tweets():
    user = get_active_user()

    if not user:
        print("Login first")
        return

    query = """
        SELECT t.id, t.tweet
        FROM tweets t
        JOIN likes l ON l.tweet_id = t.id
        WHERE l.user_id = %s
    """

    tweets = execute_query(query, (user['id'],), fetch="all")

    if not tweets:
        print("No liked tweets")
        return

    for tweet in tweets:
        print(f"{tweet['id']} | {tweet['tweet']}")


def show_liked_users():
    tweet_id = input("Enter tweet id: ")

    query = """
        SELECT u.username
        FROM users u
        JOIN likes l ON l.user_id = u.id
        WHERE l.tweet_id = %s
    """

    users = execute_query(query, (tweet_id,), fetch="all")

    if not users:
        print("No likes yet")
        return

    for user in users:
        print(user['username'])
