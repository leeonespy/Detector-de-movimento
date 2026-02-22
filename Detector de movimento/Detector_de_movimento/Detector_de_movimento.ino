
int movi = A1;

void setup() {
  // put your setup code here, to run once:
  Serial.begin(9600);

}

void loop() {
  // put your main code here, to run repeatedly:
  bool distanc = analogRead(movi);
  Serial.println(distanc);
  delay(200);

}
