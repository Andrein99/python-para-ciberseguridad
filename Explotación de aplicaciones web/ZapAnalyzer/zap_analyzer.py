from zapv2 import ZAPv2
from dotenv import load_dotenv
import os
import time
import streamlit as st
from collections import defaultdict
from urllib.parse import urlparse

class ZapAnalyzer:
    """
    Clase para manejar el escaneo de una web utilizando OWASP ZAP.

    Attributes:
        target_url (str): URL objetivo para el escaneo.
        zap (ZAPv2): Instancia de la API de ZAP.
    """
    RISK_MAPPING = {
        "Informational": 0,
        "Low": 1,
        "Medium": 2,
        "High": 3
    }

    def __init__(self, target_url):
        """
        Inicializa ZapAnalyzer con la URL objetivo y configura la instancia de ZAP.

        Args:
            target_url (str): URL objetivo para el escaneo.
        
        Raises:
            ValueError: Si no se encuentra la clave de API en las variables de entorno.
        """
        load_dotenv() # Se carga la variable de entorno desde .env
        api_key = os.getenv("ZAP_API_KEY")
        if not api_key:
            raise ValueError("API Key no encontrada. Asegúrate de definir ZAP_API_KEY en un fichero .env en la carpeta de este script.")
        self.target_url = target_url
        self.zap = ZAPv2(apikey=api_key, proxies={"http": "http://127.0.0.1:8080", "https": "http://127.0.0.1:8080"})

    def start_spidering(self):
        """
        Inicia el escaneo de araña (spidering) en la URL objetivo.

        Returns:
            list: Lista de resultados del escaneo.
        """
        scan_id = self.zap.spider.scan(self.target_url)
        while int(self.zap.spider.status(scan_id)) < 100:
            time.sleep(2) # Waiting to finish the process.
        return self.zap.spider.results()
    
    def passive_scan(self):
        """
        Realiza un escaneo pasivo en la URL objetivo.

        Returns:
            list: Lista de alertas generadas por el escaneo pasivo.
        """
        self.zap.pscan.enable_all_scanners()
        self.zap.urlopen(self.target_url)
        while int(self.zap.pscan.records_to_scan) > 0:
            time.sleep(2)
        return self.zap.core.alerts()
    
    def active_scan(self):
        """
        Realiza un escaneo activo en la URL objetivo.

        Returns:
            list: Lista de alertas generadas por el escaneo activo.
        """
        self.start_spidering()
        scan_id = self.zap.ascan.scan(self.target_url)
        while int(self.zap.ascan.status(scan_id)) < 100:
            time.sleep(2)
        return self.zap.core.alerts()
    
    def display_results(self):
        """
        Muestra los resultados del escaneo en la interfaz de Streamlit.
        """
        st.title("Web Spidering and Passive/Active Scan Tool")
        operation = st.radio("Selecciona la operación", ("Spidering", "Passive Scan", "Active Scan"))
        if (st.button('Start Operation')):
            try:
                if (operation == "Spidering"):
                    results = self.start_spidering()
                    st.success('El proceso de spidering se ha completado satisfactoriamente.')
                    self._display_urls(results)
                elif (operation == "Passive Scan"):
                    results = self.passive_scan()
                    st.success('El proceso de escaneo pasivo se ha completado satisfactoriamente.')
                    self._display_alerts(results)
                elif (operation == "Active Scan"):
                    results = self.active_scan()
                    st.success('El proceso de escaneo activo se ha completado satisfactoriamente.')
                    self._display_alerts(results)

            except Exception as e:
                st.error(f"Error: {str(e)}")

    def _display_urls(self, results):
        """
        Muestra las URLs obtenidas del spidering.

        Args:
            results (list): Lista de URLs obtenidas del spidering.
        """
        organized_results = defaultdict(list) # By default set a list to a new entry(key) of the dictionary

        for url in results:
            parsed_url = urlparse(url)
            path = parsed_url.path
            if (not path.endswith('/')): # If it finds a file
                path = '/'.join(path.split('/')[:-1]) # split the url by /, and erase the file name, and put it together again
            organized_results[path].append(url)

        for path, urls in sorted(organized_results.items()):
            st.subheader(path)
            for url in sorted(urls):
                st.write(f"[{url}]({url})")

    def _display_alerts(self, alerts):
        """
        Muestra las alertas generadas por el escaneo.

        Args:
            alerts (list): Lista de alertas generadas por el escaneo.
        """
        alerts_sorted = sorted(alerts, key=lambda x: self.RISK_MAPPING.get(x['risk'], -1), reverse=True)
        for alert in alerts_sorted:
            st.write(f"**{alert['alert']}** - {alert['risk']} Risk")
            st.write(f"URL: {alert["url"]}")
            st.write(f"Description: {alert['description']}")
            st.write(f"Solution: {alert['solution']}")

def main():
    target_url = st.text_input("Introduce la URL:", "http://192.168.20.133:8899/reflected_xss.php")
    analyzer = ZapAnalyzer(target_url)
    analyzer.display_results()

if (__name__ == '__main__'):
    main()
    