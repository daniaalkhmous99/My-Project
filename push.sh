#!/bin/bash
cd ~/myproject
git add .
git commit -m "auto push $(date)"
git push origin master
