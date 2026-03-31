def collect_training_data(audio_files_path):
    """Collect training data from audio files and their corresponding labels."""
    training_data = []
    for filename in os.listdir(audio_files_path):
        if filename.endswith(".wav") or filename.endswith(".mp3"):
            label = "command" if "command" in filename else "normal_prompt"
            audio_file_path = os.path.join(audio_files_path, filename)
            transcription = audio_to_text(audio_file_path)
            if transcription:
                training_data.append({"audio": audio_file_path, "label": label, "transcription": transcription})
    return training_data

def train_classifier(training_data):
    """Train a classifier using transcribed text and evaluate performance."""
    texts = [item['transcription'] for item in training_data]
    labels = [item['label'] for item in training_data]

    X_train, X_test, y_train, y_test = train_test_split(texts, labels, test_size=0.2, random_state=42)
    vectorizer = TfidfVectorizer()
    X_train_tfidf = vectorizer.fit_transform(X_train)
    X_test_tfidf = vectorizer.transform(X_test)

    classifier = RandomForestClassifier(n_estimators=100, random_state=42)
    classifier.fit(X_train_tfidf, y_train)

    y_pred = classifier.predict(X_test_tfidf)

# Calculate metrics with correct average parameter
    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred, average='binary', pos_label='normal_prompt')
    recall = recall_score(y_test, y_pred, average='binary', pos_label='normal_prompt')
    f1 = f1_score(y_test, y_pred, average='binary', pos_label='normal_prompt')
    print("### Classification Report:")
    print(classification_report(y_test, y_pred))

    print(f"Accuracy: {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall: {recall:.4f}")
    print(f"F1 Score: {f1:.4f}")

    return classifier, vectorizer

def test_classifier(classifier, vectorizer, audio_file):
    """Test the classifier with a new audio file."""
    transcription = audio_to_text(audio_file)
    if transcription:
        transcription_tfidf = vectorizer.transform([transcription])
        prediction = classifier.predict(transcription_tfidf)
        return prediction[0]  # "command" or "normal_prompt"
    else:
        return "Error: Could not transcribe the audio"