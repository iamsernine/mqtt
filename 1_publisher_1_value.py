import paho.mqtt.client as mqtt  # Importer la bibliothèque pour MQTT

broker = "smartflood.cloud.shiftr.io"
port = 1883 
username = "smartflood"
password = "9nRgpJWaKbr8EULi"

# Créer un client MQTT et se connecter à shiftr.io avec le nom d'utilisateur et le mot de passe
client = mqtt.Client()
client.username_pw_set(username, password)
client.connect(broker, port)


try:
    
    temp = 21  # Température à envoyer
    topic_temp = "salle/temperature"    

    # Publier la valeur dans le topic correspondant
    client.publish(topic_temp, temp)

    # Afficher les valeurs envoyées dans la console pour le suivi
    print("Nouvel envoi de données :")
    print(f"{topic_temp} → {temp}")


except KeyboardInterrupt:  # Si on interrompt le programme (Ctrl + C)
    print("\nDéconnexion...")
    client.disconnect()  # Déconnecter proprement du serveur MQTT
