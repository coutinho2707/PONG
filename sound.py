import os
import pygame


class SoundManager:
    def __init__(self):
        pygame.mixer.init()
        self.sounds = {}
        self._load("hit", "sounds/piuw.mp3", volume=0.5)
        self._load("player_score", "sounds/eu-te-amo-gremio.mp3", volume=0.8)
        self._load("opponent_score", "sounds/toma_7yr0GBP.mp3", volume=1.0)
        self._load("player_win", "sounds/super-gremio.mp3", volume=1.0)
        self._load("opponent_win", "sounds/aceitaderrotaporra.mp3", volume=1.0)
        self._load_music("sounds/MONTAGEM TOMADA (Official Visualiser) [TubeRipper.net].mp3", volume=0.1)

    def _load(self, name, path, volume=1.0):
        if os.path.exists(path):
            sound = pygame.mixer.Sound(path)
            sound.set_volume(volume)
            self.sounds[name] = sound

    def _load_music(self, path, volume=1.0):
        self.has_music = os.path.exists(path)
        if self.has_music:
            pygame.mixer.music.load(path)
            pygame.mixer.music.set_volume(volume)

    def play_hit(self):
        if "hit" in self.sounds:
            self.sounds["hit"].play()

    def play_player_score(self):
        if "player_score" in self.sounds:
            self.sounds["player_score"].play()

    def play_opponent_score(self):
        if "opponent_score" in self.sounds:
            self.sounds["opponent_score"].play()

    def play_player_win(self):
        if "player_win" in self.sounds:
            self.sounds["player_win"].play()

    def play_opponent_win(self):
        if "opponent_win" in self.sounds:
            self.sounds["opponent_win"].play()

    def play_music(self):
        if self.has_music:
            pygame.mixer.music.play(-1)

    def stop_music(self):
        pygame.mixer.music.stop()