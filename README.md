# PC-425 · Eine Dipolkraft bei verschwindendem Energiefluss

**Theoretisch beantwortet und lokal auditiert, 2. Dezember 2026. Der vorgeschlagene Laborversuch steht aus.** Zwei gleich starke, gekreuzte Lichtstrahlen können auf einer ganzen Ebene das magnetische Feld und den mittleren Energiefluss auslöschen. Ein dort platzierter elektrischer Dipol erfährt trotzdem eine Kraft entlang der Ebene. Kehrt man die gemeinsame Ausbreitungsrichtung um, kehrt sich auch die Kraft um. Der Intensitätsgradient in dieser Richtung und die Interferenzstrahlung eines elektrischen und eines magnetischen Dipols tragen am Messpunkt exakt null bei. Das trennt die mit dem räumlich veränderlichen optischen Spin verbundene **Abweichung von einer reinen Energiefluss-Vorhersage**. Dieselbe Kraft lässt sich als Übertragung des kanonischen Impulses beschreiben. [Offizielle Aufgabe](https://openrsi.foundation/openrsi-physics/#commons/p/PC-425) · [Zweistrahlrechnung und Messvorschrift](nodal-test.md)

Bei fest vorgegebener Gesamtintensität liegt der beste Kreuzungswinkel der beiden Strahlen bei **109,47 Grad**. Vertauscht man die elektrische und magnetische Polarisation, erhält man den entsprechenden Einzelversuch mit einem magnetischen Dipol. Drei voneinander unabhängige Kraftdifferenzen bestimmen an derselben gemischt reagierenden Sonde die elektrischen und magnetischen Beiträge und ihre wechselseitige Abstrahlung. Eine vierte Messung überprüft die Vorhersage des Modells. Die Zweistrahlfelder und die grundlegende Dipolkraft sind bekannte Ergebnisse. Hier werden die Auswertung, ihre Fehlergrenzen und die Voraussetzungen für einen aussagekräftigen Versuch bestimmt. [Primärarbeit zum Zweistrahlfeld](https://doi.org/10.1103/PhysRevX.5.011039) · [Früherer Versuchsvorschlag mit evaneszenten Wellen](https://doi.org/10.1140/epjp/s13360-021-01138-z)

## Was eine reale Messung entscheiden kann

- **Kleine Glasperle.** Eine vollständige elektromagnetische Streurechnung ergibt für eine transparente 50-nm-Siliziumdioxidkugel bei 1064 nm und den angegebenen Strahlintensitäten **14,62 Attonewton**, gegenüber 14,76 Attonewton für den elektrischen Dipol allein. Ein Attonewton ist ein Milliardstel eines Milliardstel Newton. Der elektrische Quadrupol erzeugt knapp ein Prozent Korrektur. Auch sie wechselt das Vorzeichen beim Umkehren der Strahlen. Die Größenabhängigkeit oder eine eigene Kalibrierung ist deshalb erforderlich. [Streurechnung und kontrollierter Abbruch der Multipolsumme](finite-probe.md)
- **Einzelnes Atom.** Für einen elektrischen Dipolübergang liefern Impuls und Zahl der emittierten Photonen gemeinsam einen Test. Im vorgeschlagenen Strontiumversuch beträgt die erwartete Geschwindigkeitsänderung 2,84 mm/s. Die angenommenen Orts-, Zähl- und Ausrichtungsfehler sind für einen zukünftigen Versuch angegeben. [Messprotokoll und Fehlerbudget](measurement.md)
- **Vorhandene Messdaten.** Vier publizierte Impulsmessungen an Rubidium wurden neu ausgewertet. Für jeden einzelnen Wert war der erwartete Unterschied der zwei Vorhersagen kleiner als seine angegebene Messunsicherheit. Die größte Trennung entspricht 0,71 dieser Unsicherheit. Aus den veröffentlichten Zahlen lässt sich der gesuchte Einzelbeitrag nicht belastbar bestätigen. [Daten, Quellen und Auswertung](literature.md)

## Selbst nachprüfen

Öffne im Projektordner ein Terminal. Die ersten drei Befehle brauchen nur Python 3.

~~~sh
python3 -I verify_null.py
python3 -I verify_atom.py
python3 -I check_published_data.py
~~~

Die vollständige Kugelrechnung braucht zusätzlich NumPy und SciPy. Auf diesem Mac wurde sie mit einer bereits vorhandenen Forschungsumgebung ausgeführt. Solange diese Umgebung verfügbar ist, genügt dieser Befehl:

~~~sh
python3 -I verify_finite_probe.py
~~~

Verwendete Versionen waren NumPy 2.5.5 und SciPy 1.18.1. Auf einem anderen Rechner mit installiertem NumPy und SciPy kann stattdessen der dortige Python-Interpreter verwendet werden. Die Vergleichsausgaben sind [Nullversuch](null_output.txt), [Atom](atom_output.txt), [publizierte Messwerte](published_data_output.txt) und [Kugel](finite_probe_output.txt). [Arbeitsprotokoll](log.md)
