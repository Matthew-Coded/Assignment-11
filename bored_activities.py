import requests


url = "https://bored-api.appbrewery.com"
favorite_activities = []


def get_random_activity():
    """
    Get a completely random activity suggestion
    
    API: https://bored-api.appbrewery.com/random
    """

    print("\nGetting a random activity")

    response = requests.get(f'{url}/random')

    if response.status_code == 200:
        data = response.json()

        print('\nRandom activity suggestion:')
        print('==============================')
        print('Activity: ', data['activity'])
        print('Type: ', data['type'].capitalize())
        print('Participants: ', data['participants'])

        return data
    
    else:
        print('There was an error getting activities. Please try again!')
        return None
    

def get_activity_by_type():
    """
    Let user choose an activity type and get a suggestion
    
    API: https://bored-api.appbrewery.com/filter?type={type}
    
    Types: education, recreational, social, diy, charity, cooking, relaxation, music, busywork
    """

    print('\nChoose a type: ')
    print('education, recreational, social, diy, charity, cooking, relaxation, music, busywork')
    activity_type = input('Enter a type: ').lower()

    response = requests.get(f'{url}/filter?type={activity_type}')

    if response.status_code == 200:
        data = response.json()

        if isinstance(data, list) and len(data) > 0:
            activity = data[0]
            print('\nActivity suggestion by type:')
            print('=================================')
            print('Activity: ', activity['activity'])
            print('Type: ', activity['type'].capitalize())
            print('Participants: ', activity['participants'])
            return activity
        
        else:
            print('No activities found for that type.')
            return None
        
    else:
        print('There was an error getting activites. Try again.')
        return None
    
    
def get_activity_by_participants():
    """
    Get activity suggestions based on number of participants
    
    API: https://bored-api.appbrewery.com/filter?participants={number}
    """
    num = input('\nHow many participants? ').strip()
    if not num.isdigit() or int(num) <= 0:
        print('Please enter a whole number of 1 or more.')
        return None
    
    response = requests.get(f'{url}/filter', params={'participants': int(num)})

    if response.status_code == 200:
        data = response.json()

        if isinstance(data, list) and len(data) > 0:
            activity = data[0]
            print('\nActivity suggestion by participants:')
            print('========================================')
            print('Activity: ', activity['activity'])
            print('Type: ', activity['type'].capitalize())
            print('Participants: ', activity['participants'])
            return activity
        
        else:
            print('No activities found for that number.')
            return None
        
    elif response.status_code in (400, 404):
        print('No activites found for that number')
        return None
        
    else:
        print("There was an error getting activities. Please try again!")
        return None
    

def save_favorite_activity(activity):
    """
    Get an activity and save it to a text file
    """
    if activity is None:
        print("\nYou haven't found an activity yet.")
        return
    
    choice = input('Save this activity to favorites? (y/n): ').lower()
    if choice == 'y':
        favorite_activities.append(activity)
        print('Activity saved!')

    else:
        print('Activity not saved.')
         

def view_saved_activities():
    """
    Read and display saved activities from file
    """
    print('\nSaved Activities:')
    print('====================')
    if len(favorite_activities) == 0:
        print('No activites saved.')

    else:
        for i, a in enumerate(favorite_activities, start=1):
            print(f'{i}. {a['activity']} (Type: {a['type']}, Participants: {a['participants']})')


def show_menu():
    """Display the main menu"""
    print("\nBored Activity Finder")
    print("=" * 21)
    print("1. Get a random activity")
    print("2. Get activity by type")
    print("3. Get activity by participants")
    print("4. Save my favorite activities")
    print("5. View my saved activities")
    print("6. Exit")


def main():
    print("Welcome to the Bored Activity Finder!")

    current_activity = None

    while True:
        show_menu()
        choice = input("\nChoose an option (1-8): ")

        if choice == "1":
            current_activity = get_random_activity()
        elif choice == "2":
            current_activity = get_activity_by_type()
        elif choice == "3":
            current_activity = get_activity_by_participants()
        elif choice == "4":
            save_favorite_activity(current_activity)
        elif choice == "5":
            view_saved_activities()
        elif choice == "6":
            print("\nGoodbye! Have fun!")
            break
        else:
            print("Invalid choice! Please pick 1-6.")


if __name__ == "__main__":
    main()

    