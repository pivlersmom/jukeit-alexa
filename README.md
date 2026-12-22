# JUKEIT Alexa

🇩🇪 [Deutsch weiter unten](#deutsch)

Talk to the [JUKEIT](https://github.com/pivlersmom/party-jukebox) jukebox through your Echos:

> "Alexa, open my jukebox" – "Play the latest episode of … for Max"

Everyone keeps their own position in a podcast, and the sound comes from the speaker you assigned to the Echo – any speaker in Music Assistant, it does not have to be paired with Alexa.

> **Status: still being tested.** Feedback is welcome in the [issues](https://github.com/pivlersmom/jukeit-alexa/issues).

## What this integration does
Amazon needs an address on the internet with a valid certificate. This integration creates a webhook with a secret address in Home Assistant and passes every request on to JUKEIT unchanged. JUKEIT checks Amazon's signature on each request and answers. The integration does nothing else.

## Requirements
- Home Assistant OS or Supervised with the JUKEIT app (add-on), version 0.61.0 or later
- **Nabu Casa** (Home Assistant Link), or your own https address on port 443 with a valid certificate
- A free Amazon developer account, with the **same Amazon account as your Echos**

No AWS account and no open port is needed when you use Nabu Casa.

## Setup
1. **Install:** open HACS → ⋮ → *Custom repositories*, add `https://github.com/pivlersmom/jukeit-alexa` as *Integration*, download it and restart Home Assistant.
2. *Settings → Devices & services → Add integration → JUKEIT Alexa* → confirm.
3. In JUKEIT open **⚙ → Setup → Set up voice commands → Speaking with Alexa**. The page shows the remaining steps and has buttons to copy the language model and the address:
   - [Alexa developer console](https://developer.amazon.com/alexa/console/ask) → **Create Skill**: name *Jukebox*, the language of your Echos, model *Custom*, hosting *Provision your own*, empty template
   - **JSON Editor**: paste the language model, save, **Build skill**
   - **Endpoint**: HTTPS, paste the address into *Default Region*, certificate type *"My development endpoint has a certificate from a trusted certificate authority"*, save
   - **Test**: switch to *Development*
4. Say "Alexa, open my jukebox" to each Echo and then a wish. The Echo then appears in JUKEIT and you assign it to a speaker under *Controlled from*.

Do not publish the skill. In development mode it works on all Echos of your own account.

## Good to know
- The language model contains your own podcasts, playlists, people and speakers. After adding new ones, copy it again and rebuild.
- The name can be changed in JUKEIT. A single common word such as "Jukebox" is not a good choice: on an Echo Show 15 it opened an app from the store.
- The sound comes from the assigned speaker. If the Echo itself should play, see the [guide to voice commands](https://github.com/pivlersmom/party-jukebox/blob/main/docs/voice-commands.md), section 4.
- The name is always needed. A plain "Alexa, play …" still goes to Amazon.
- Echos in Amazon Kids mode may block the skill. This has not been tested yet.

---

# Deutsch

Mit der Jukebox [JUKEIT](https://github.com/pivlersmom/party-jukebox) über deine Echos sprechen:

> „Alexa, öffne meine Jukebox“ – „Spiele die neueste Folge von … für Max“

Jeder behält seine eigene Stelle im Podcast, und der Ton kommt aus dem Lautsprecher, den du dem Echo zugeordnet hast – aus jedem Lautsprecher in Music Assistant, er muss nicht mit Alexa gekoppelt sein.

> **Stand: noch in Erprobung.** Rückmeldungen gern in den [Issues](https://github.com/pivlersmom/jukeit-alexa/issues).

## Was diese Erweiterung macht
Amazon braucht eine Adresse im Internet mit gültigem Zertifikat. Die Erweiterung legt in Home Assistant einen Webhook mit geheimer Adresse an und gibt jede Anfrage unverändert an JUKEIT weiter. JUKEIT prüft bei jeder Anfrage die Unterschrift von Amazon und antwortet. Mehr macht die Erweiterung nicht.

## Voraussetzungen
- Home Assistant OS oder Supervised mit der App (Add-on) JUKEIT ab Version 0.61.0
- **Nabu Casa** (Home Assistant Link) oder eine eigene https-Adresse auf Port 443 mit gültigem Zertifikat
- ein kostenloses Amazon-Entwicklerkonto, mit **demselben Amazon-Konto wie deine Echos**

Mit Nabu Casa brauchst du weder ein AWS-Konto noch einen offenen Port.

## Einrichtung
1. **Installieren:** HACS → ⋮ → *Benutzerdefinierte Repositories*, `https://github.com/pivlersmom/jukeit-alexa` als *Integration* hinzufügen, herunterladen, Home Assistant neu starten.
2. *Einstellungen → Geräte & Dienste → Integration hinzufügen → JUKEIT Alexa* → bestätigen.
3. In JUKEIT **⚙ → Einrichtung → Sprachbefehle einrichten → Sprechen mit Alexa** öffnen. Die Seite zeigt die übrigen Schritte und hat Knöpfe zum Kopieren von Sprachmodell und Adresse:
   - [Alexa-Entwicklerkonsole](https://developer.amazon.com/alexa/console/ask) → **Create Skill**: Name *Jukebox*, Sprache Deutsch, Modell *Custom*, Hosting *Provision your own*, leere Vorlage
   - **JSON Editor**: Sprachmodell einfügen, speichern, **Build skill**
   - **Endpoint**: HTTPS, Adresse bei *Default Region* einfügen, Zertifikat *„My development endpoint has a certificate from a trusted certificate authority“*, speichern
   - **Test**: auf *Development* stellen
4. Zu jedem Echo einmal „Alexa, öffne meine Jukebox“ sagen und dann einen Wunsch. Danach erscheint der Echo in JUKEIT, und du ordnest ihn unter *Wird bedient über* einem Lautsprecher zu.

Den Skill nicht veröffentlichen. Im Entwicklungsmodus läuft er auf allen Echos deines eigenen Kontos.

## Gut zu wissen
- Der Ton kommt aus dem zugeordneten Lautsprecher. Soll der Echo selbst spielen: [Anleitung Sprachbefehle](https://github.com/pivlersmom/party-jukebox/blob/main/docs/sprachbefehle.de.md), Abschnitt 4.
- Das Sprachmodell enthält deine eigenen Podcasts, Playlists, Personen und Lautsprecher. Kommen neue dazu: neu kopieren und neu bauen.
- Den Rufnamen kannst du in JUKEIT ändern. Ein einzelnes Allerweltswort wie „Jukebox“ ist ungünstig: Auf einem Echo Show 15 öffnete sich damit eine App aus dem Store.
- Der Rufname gehört immer dazu. Ein bloßes „Alexa, spiele …“ geht weiter an Amazon.
- Echos im Kindermodus (Amazon Kids) blockieren den Skill möglicherweise. Das ist noch nicht getestet.
