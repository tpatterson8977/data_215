

class history_config:
    def __init__(self, title = None):
        self.title = title
        self.game_query = (
            f"SELECT * "
            f"FROM games_data "
            f"WHERE title LIKE '%{self.title}%'"  
        )
        

class sql_database:
    """
    Class for constructing SQL database queries.
    """
    def __init__(self, title = None):
        """
        This function contains all of the necessary queries to pull data from gaming_db in Azure. The following queries are available:

        games_query: Pulls all of the data from the games table
            REQUIRES: title
        """
        self.title = title
        self.games_query = (f"""
        SELECT * 
        FROM games
        WHERE title LIKE '%{self.title}%' 
        """)

# Players Table Query

class PlayersQuery:
    def __init__(self):
        self.query = """
        SELECT *
        FROM players_data
        """


# Games Table Query

class GamesQuery:
    def __init__(self):
        self.query = """
        SELECT *
        FROM games_data
        """