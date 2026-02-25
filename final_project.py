import requests 
import re
from bs4 import BeautifulSoup
import json
from urllib.parse import urljoin, urlparse
import math

class Matches: 

    def __init__(self, match_list, team_num): 
        self.team_number = team_num
        self.match_list = match_list
        self.auto_scores = []
        self.teleop_scores = []

    def addMatchData(self, match, participant):
        if re.search("R.$", participant["match_participant_key"]): 
            self.auto_scores.append(match["red_auto_score"])
            self.teleop_scores.append(match["red_score"])

        else: 
            self.auto_scores.append(match["blue_auto_score"])
            self.teleop_scores.append(match["blue_score"])

    def setMatches(self): 
        for match in self.match_list: 
            for participant in match["participants"]: 
                if participant["team_key"] == self.team_number: 
                    self.addMatchData(match, participant)

    def getAvgAutoScores(self): 
        if len(self.auto_scores) != 0: 
            avg_auto = sum(self.auto_scores) / len(self.auto_scores)
            return round(avg_auto, 2)
    
    def getAvgTeleopScores(self): 
        if len(self.teleop_scores) != 0:
            avg_teleop = sum(self.teleop_scores) / len(self.teleop_scores)
            return round(avg_teleop, 2)

class Rankings: 

    def __init__(self, ranking_list, team_num): 
        self.team_number = team_num
        self.ranking_list = ranking_list
        self.ranking = None
        self.opr = None

    def addRankingData(self): 
        for team in self.ranking_list: 
            if team["team_key"] == self.team_number: 
                   self.ranking = team["rank"]
                   self.opr = team['np_opr']
                   exit 

    def getRanking(self): 
        return self.ranking
    
    def getOPR(self): 
        if self.opr:
            return round(self.opr, 2)
        return None
        
class Team: 

    def __init__(self, rankings, matches):

        self.ranking = rankings.getRanking()
        self.opr = rankings.getOPR()
        self.avg_teleop = matches.getAvgTeleopScores()
        self.avg_auto = matches.getAvgAutoScores()

    def __repr__(self): 
        display = "\nRank: " + str(self.ranking) + "\nOPR: " + str(self.opr) + "\nAverage Score: " + str(self.avg_teleop) + "\nAverage Autonomous: " + str(self.avg_auto) + "\n"
        return display 
    
    def getRanking(self): 
        return self.ranking
    
    def getOPR(self): 
        return self.opr
    
    def getAvgTeleop(self): 
        return self.avg_teleop
    
    def getAvgAuto(self): 
        return self.avg_auto


class Event: 

    def __init__(self): 
        self.team_map = {}

    def __repr__(self):
        return(str(self.team_map))
        
    def addTeam(self, team_num, team): 
        self.team_map[team_num] = team

    def addAllTeams(self, rank_list, match_list): 
        for team in rank_list: 
            team_num = team["team_key"] 
            new_rankings = Rankings(rank_list, team_num)
            new_rankings.addRankingData() 
            new_matches = Matches(match_list, team_num)
            new_matches.setMatches() 
            new_team = Team(new_rankings, new_matches)
            self.addTeam(team_num, new_team)

    def getTeam(self, team_num): 
        return self.team_map[team_num]
    
    def compareTeams(self, team_1, team_2): 
        compare_score_1 = 0
        compare_score_2 = 0

        if self.compareRanking(team_1, team_2) == team_1: 
            compare_score_1 += 1
        else: 
            compare_score_2 += 1

        if self.compareOPR(team_1, team_2) == team_1: 
            compare_score_1 += 1
        else: 
            compare_score_2 += 1

        if self.compareAuto(team_1, team_2) == team_1: 
            compare_score_1 += 1
        else: 
            compare_score_2 += 1

        if self.compareTeleop(team_1, team_2) == team_1: 
            compare_score_1 += 1
        else: 
            compare_score_2 += 1

        if compare_score_1 > compare_score_2: 
            return team_1
        elif compare_score_2 > compare_score_1: 
            return team_2
        else: 
            return None


    def compareRanking(self, team_1, team_2): 
        ranking_1 = self.team_map[team_1].getRanking()
        ranking_2 = self.team_map[team_2].getRanking()

        if ranking_1 < ranking_2: 
            return team_1
        else: 
            return team_2
        
    def compareOPR(self, team_1, team_2): 
        opr_1 = self.team_map[team_1].getOPR()
        opr_2 = self.team_map[team_2].getOPR()

        if opr_1 > opr_2: 
            return team_1
        else: 
            return team_2
        
    def compareAuto(self, team_1, team_2): 
        auto_score_1 = self.team_map[team_1].getAvgAuto()
        auto_score_2 = self.team_map[team_2].getAvgAuto()

        if auto_score_1 > auto_score_2: 
            return team_1
        else: 
            return team_2
        
    def compareTeleop(self, team_1, team_2): 
        teleop_score_1 = self.team_map[team_1].getAvgTeleop()
        teleop_score_2 = self.team_map[team_2].getAvgTeleop()

        if teleop_score_1 > teleop_score_2: 
            return team_1
        else: 
            return team_2


def web_scraper(url): 
    response = requests.get(url)
    bsoup = BeautifulSoup(response.text,"html.parser")
    data = bsoup.find(type = "application/json").string
    file = json.loads(str(data))
    return file

url = "https://theorangealliance.org/events/2425-IL-CCM2"

file = web_scraper(url)

rank_list = file['props']['pageProps']['rankings']
match_list = file['props']['pageProps']['matches']

my_comp = Event()
my_comp.addAllTeams(rank_list, match_list)
better_team = my_comp.compareTeams('22266', '19648') 
print(better_team + " is the better team")
print(my_comp.getTeam(better_team))


             
