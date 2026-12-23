# iphone-inside

Reel: the parts inside an iPhone, what they do, and how Face ID is protected. From `reels/`: `./make.sh iphone-inside`.
Voice: ElevenLabs "Laloosh", 1.15x. All drawings made here; the layout is a simplified illustration, not one exact model.

Sources, read as search results on 2026-12-23 (support.apple.com itself could not be opened from here):
- Face ID (thousands of dots, under 1 in 1,000,000 for a random person with one enrolled face, five failed tries then the
  passcode): https://support.apple.com/en-us/102381. Face data never leaving the device: Apple's Face ID Security Guide.
- Secure Enclave, a separate subsystem built into the chip: Apple Platform Security guide.
- Stolen Device Protection, iOS 17.3 or later: https://support.apple.com/en-us/120340
- Parts (battery the largest, board, chip): iFixit teardowns. The Taptic Engine being the vibration motor is general knowledge.
