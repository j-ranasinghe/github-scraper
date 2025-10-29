import csv
from github import Github, Auth

# Create an Auth object using personal access token
auth = Auth.Token("access token")

# Pass it to Github
g = Github(auth=auth)

# specify topic and number of repos to fetch
topic = "python"
num_repos = 200

# open csv file to write data
with open('repo_data.csv', mode='w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(
        ['Repository Name', 'Description', 'Language', 'Creation Date', 'Last Update', 'Forks', 'Stars', 'Issues',
         'Pull Requests', 'Contributors', 'User Name', 'Bio', 'Location', 'Email',
         'Account Creation Date', 'Followers', 'Following', 'Public Repos'])

    # get repos based on topic and add data to csv file
    for repo in g.search_repositories(query='topic:{} sort:stars-desc'.format(topic))[:num_repos]:
        repo_data = []
        repo_data.append(repo.name)
        repo_data.append(repo.description)
        repo_data.append(repo.language)
        repo_data.append(repo.created_at.strftime('%Y-%m-%d'))
        repo_data.append(repo.updated_at.strftime('%Y-%m-%d'))
        repo_data.append(repo.forks_count)
        repo_data.append(repo.stargazers_count)
        repo_data.append(repo.open_issues_count)
        repo_data.append(repo.get_pulls().totalCount)
        repo_data.append(repo.get_contributors().totalCount)

        # try to access user data and add to repo_data list, replace with 0 if not available
        try:
            user = repo.owner
            repo_data.append(user.name)
            repo_data.append(user.bio)
            repo_data.append(user.location)
            repo_data.append(user.email)
            repo_data.append(user.created_at.strftime('%Y-%m-%d'))
            repo_data.append(user.followers)
            repo_data.append(user.following)
            repo_data.append(user.public_repos)
        except:
            repo_data.extend([0] * 5)

        writer.writerow(repo_data)
