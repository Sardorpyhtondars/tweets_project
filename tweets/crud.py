from core.database_setting import execute_query
from auth.login import get_active_user

def add_new_tweet():
    user = get_active_user()

    if not user:
        print("Login first")
        return

    tweet = input("Enter tweet: ")

    query = """
        INSERT INTO tweets (user_id, tweet)
        VALUES (%s, %s)
    """
    params = (user['id'], tweet)

    execute_query(query, params)
    print("Tweet added successfully")


def show_all_tweets(page=1, per_page=10, order_by_likes=False):
    offset = (page - 1) * per_page

    query = """
        SELECT
            t.id,
            u.username,
            t.tweet,
            COUNT(l.id) AS likes
        FROM tweets t
        JOIN users u ON u.id = t.user_id
        LEFT JOIN likes l ON l.tweet_id = t.id
        GROUP BY t.id, u.username
    """

    if order_by_likes:
        query += " ORDER BY likes DESC"

    query += " LIMIT %s OFFSET %s"

    tweets = execute_query(query, (per_page, offset), fetch="all")

    if not tweets:
        print("No tweets yet")
        return False

    for tweet in tweets:
        print(f"{tweet['id']} | @{tweet['username']} | {tweet['tweet']} | ❤️ {tweet['likes']}")

    return True


def show_my_tweets():
    user = get_active_user()

    if not user:
        print("Login first")
        return

    query = """
        SELECT id, tweet
        FROM tweets
        WHERE user_id = %s
    """

    tweets = execute_query(query, (user['id'],), fetch="all")

    if not tweets:
        print("You have no tweets")
        return

    for tweet in tweets:
        print(f"{tweet['id']} | {tweet['tweet']}")


def delete_my_tweet():
    user = get_active_user()

    if not user:
        print("Login first")
        return

    tweet_id = input("Enter tweet id to delete: ")

    query = """
        DELETE FROM tweets
        WHERE id = %s AND user_id = %s
    """

    execute_query(query, (tweet_id, user['id']))
    print("Tweet deleted")
