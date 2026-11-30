#!/bin/bash
##Script per instal·lar Veyon Master (PER PROFES!) en Ubuntu Live

##live fix?
#sudo apt update

##Si ja existeix el fitxer esborrar
#if [ -f "veyon.deb" ]
#then
#   rm veyon.deb
#fi

##Descarreguem la darrera versió
#version=`lsb_release -sr`
#if [ $version == "20.04"  ]
#then
#  wget "http://fog.copernic.cat/veyon/veyon.deb" -O veyon.deb
#else
#  echo "Versió no compatible. Ubuntu 20.04"
#  exit 1
#fi


##Acabar script si també falla la descàrrega
#if [ ! -f "veyon.deb" ]; then
#    echo "No s'ha trobat el programa"
#    exit 1
#fi

#Descarreguem la clau pública
wget "http://fog.copernic.cat/veyon/veyon_key"

#Instal·lar dependències i el deb
#sudo apt-get -y install libqca-qt5-2 libqca-qt5-2-plugins libfakekey0 libqt5dbus5 libqt5gui5 libqt5network5 libqt5svg5 libqt5widgets5 libxcb-xinerama0 libxcb-xinput0 qt5-gtk-platformtheme
#sudo apt-get -f install
#sudo apt-get -y install libqca-qt5-2 libqca-qt5-2-plugins libfakekey0 libqt5dbus5 libqt5gui5 libqt5network5 libqt5svg5 libqt5widgets5 libxcb-xinerama0 libxcb-xinput0 qt5-gtk-platformtheme
#sudo dpkg -i veyon.deb

#Eliminem claus per si un cas
sudo rm -r /etc/veyon/keys

#Crear el directori on s'emmagatzemaran la clau privada
sudo mkdir -p /etc/veyon/keys/private/teacher/
sudo mkdir -p /etc/veyon/keys/public/teacher/

#Copiar les claus
clear
wget --user profecicles --ask-password --no-check-certificate http://fog.copernic.cat/privat/key_private
while [ $? -ne 0 ]
do
  clear
  echo "Password incorrecte"
  wget --user profecicles --ask-password --no-check-certificate http://fog.copernic.cat/privat/key_private
done

sudo mv key_private /etc/veyon/keys/private/teacher/key
sudo mv veyon_key /etc/veyon/keys/public/teacher/key

#Per si de cas, donar permís de lectura a tothom
sudo chmod -R +r /etc/veyon/keys/

##Instal·lar winbind i libnss-winbind
sudo apt-get -y install samba winbind libnss-winbind

##Afegir wins al fitxer nsswitch.conf
sudo sed -i s/\ dns/\ wins\ dns/ /etc/nsswitch.conf

# Importació d'alumnes
sudo veyon-cli networkobjects clear
wget http://fog.copernic.cat/veyon/alumnes.csv
sudo veyon-cli networkobjects import alumnes.csv format "%name%,%host%,%location%"
rm alumnes.csv

#canviar autenticació a clau
sudo veyon-cli config set Authentication/Method 1

# Creació de la icona
#if [ $version == "22.04" ]
#then
#    wget http://fog.copernic.cat/veyon/veyon.desktop -P ~/.local/share/applications/
#    wget http://fog.copernic.cat/veyon/veyon-profe.desktop -P ~/.local/share/applications/
#    wget http://fog.copernic.cat/veyon/veyon.png -P ~/.local/share/icons
   ## Afegim la icona al launcher
    #gsettings set com.canonical.Unity.Launcher favorites "$(gsettings get com.canonical.Unity.Launcher favorites | sed "s/, *'veyon-profe.desktop' *//g" | sed "s/'veyon-profe.desktop' *, *//g" | sed -e "s/]$/, 'veyon-profe.desktop']/")"
    # Reiniciem unity per a que surti la icona en aquesta sessió
    #unity
#fi

veyon-service & disown

#Neteja
rm veyon.deb
rm $0
clear
exit 0
