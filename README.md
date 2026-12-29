## About

A Python utility to add +234 to Nigerian mobile numbers in a vCard (.vcf) file.


## Motivation

Moved countries, changed WhatsApp and decided to chat with same friends I've been chatting with, only for their numbers to be unrecognised on WhatsApp even when they were saved in my phone. I quickly found out the issue was the absence of the country code in the phone numbers. I definitely was not going to update hundreds of contact by hand, hence this script.


## How it works

- Preview only: 

  ```
  python3 contacts_fixer contacts.vcf 
  ```

- Updates and saves a fixed copy of the contacts in the same directory as the original file as "contacts_fixed.vcf":

  ```
  python3 contacts_fixer contacts.vcf --write
  ```
