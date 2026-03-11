#include <ESP8266WiFi.h>
#include <ESP8266WebServer.h>

const char* ssid = "Nama_WiFi";
const char* password = "Password_WiFi";

ESP8266WebServer server(80);

void setup() {
  Serial.begin(115200);
  WiFi.begin(ssid, password);
  
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  
  Serial.println("\nTerhubung ke WiFi");

  server.on("/", []() {
    server.send(200, "text/plain", "ESP8266 Discord Bot Server");
  });

  server.on("/play", []() {
    String url = server.arg("url");
    if (url.length() > 0) {
      HTTPClient http;
      http.begin("http://IP_BOT_DISCORD/play?url=" + url);
      int httpCode = http.GET();
      http.end();
      server.send(200, "text/plain", "Playing: " + url);
    } else {
      server.send(400, "text/plain", "URL not provided");
    }
  });

  server.on("/pause", []() {
    HTTPClient http;
    http.begin("http://IP_BOT_DISCORD/pause");
    http.GET();
    http.end();
    server.send(200, "text/plain", "Paused");
  });

  server.on("/resume", []() {
    HTTPClient http;
    http.begin("http://IP_BOT_DISCORD/resume");
    http.GET();
    http.end();
    server.send(200, "text/plain", "Resumed");
  });

  server.on("/stop", []() {
    HTTPClient http;
    http.begin("http://IP_BOT_DISCORD/stop");
    http.GET();
    http.end();
    server.send(200, "text/plain", "Stopped");
  });

  server.begin();
  Serial.println("Server dimulai...");
}

void loop() {
  server.handleClient();
}
