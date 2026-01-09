from utils.menu import *
from tweets.crud import *
from tweets.likes import *
from core.database_setting import execute_query

PER_PAGE = 10  # Har bir sahifada ko'rsatiladigan tweetlar soni

def get_total_pages():
    query = "SELECT COUNT(*) AS total FROM tweets"
    result = execute_query(query, fetch="one")
    if result:
        total_tweets = result['total']
        total_pages = (total_tweets + PER_PAGE - 1) // PER_PAGE  # ceil division
        return max(total_pages, 1)
    return 1

def main_menu_handler():
    while True:
        print(main_menu)
        choice = input("Choose: ")

        if choice == "1":  # Show all tweets
            total_pages = get_total_pages()
            current_page = 1

            while True:
                print(f"\n--- Page {current_page}/{total_pages} ---")
                show_all_tweets(page=current_page, per_page=PER_PAGE)

                # Raqamli sahifa tanlash
                print("\nSahifani tanlang: ", end="")
                print(" | ".join(str(i) for i in range(1, total_pages + 1)))
                print("0 - Back | 3 - Like | 4 - Unlike | 5 - Order by likes")
                page_choice = input("Tanlov: ")

                if page_choice == "0":
                    break
                elif page_choice.isdigit():
                    page_choice_int = int(page_choice)

                    if 1 <= page_choice_int <= total_pages:
                        current_page = page_choice_int
                    elif page_choice_int == 3:
                        like_tweet()
                    elif page_choice_int == 4:
                        unlike_tweet()
                    elif page_choice_int == 5:
                        show_all_tweets(page=current_page, per_page=PER_PAGE, order_by_likes=True)
                    else:
                        print("Noto'g'ri raqam")
                else:
                    print("Noto'g'ri tanlov")

        elif choice == "2":  # Show my tweets
            show_my_tweets()

            print(my_tweet_menu)
            sub = input("Choose: ")

            if sub == "1":
                delete_my_tweet()
            elif sub == "2":
                show_liked_users()
            elif sub == "3":
                continue
            else:
                print("Invalid choice")

        elif choice == "3":  # Liked tweets
            show_liked_tweets()

        elif choice == "4":  # Add new tweet
            add_new_tweet()

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main_menu_handler()
