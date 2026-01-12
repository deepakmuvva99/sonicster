import librosa
import numpy as np

def extract_audio_features(file_path):
    y, sr = librosa.load(file_path, sr=None)
    
    mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
    rms = librosa.feature.rms(y=y)
    zcr = librosa.feature.zero_crossing_rate(y)

    return {
        "mfcc_mean": float(np.mean(mfcc)),
        "rms_mean": float(np.mean(rms)),
        "zcr_mean": float(np.mean(zcr))
    }
# Download and install from https://www.docker.com/products/docker-desktop