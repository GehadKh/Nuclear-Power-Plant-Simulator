The published CPU 2 project configures OA at 10h and OB at 11h. That configuration establishes the port addresses. The agreed display is a four-bit hexadecimal display with a built-in numeric input; no external BCD-to-seven-segment decoder is used.

CPU 2 pin,Connection,Check
OA0,Green status LED,Logic 1 lights it
OA1,Yellow status LED,Logic 1 lights it
OA2,Red status LED,Logic 1 lights it
OA3,Existing communication indicator,Keep its wiring unchanged
OA4,Existing acknowledgment indicator,Keep its wiring unchanged
OB0-OB3,Direct four-bit HEX display inputs,Connect OB0 to the least significant bit (D0) and OB3 to the most significant bit (D3)

Connect OB0, OB1, OB2, and OB3 directly to the corresponding four-bit numeric inputs of the HEX display. The display interprets the nibble as a hexadecimal value, so the values 00h, 01h, 02h, and 03h show 0, 1, 2, and 3 respectively. Do not insert an external decoder and do not wire OB to raw seven-segment pins. Keep the display's power and ground connections as specified by its component datasheet, and confirm the bit order against the final DEEDS schematic.
