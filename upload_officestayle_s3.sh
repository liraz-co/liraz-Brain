#!/bin/bash
# usage: BUCKET=my-bucket ./upload_officestayle_s3.sh   (needs valid AWS creds)
aws s3 cp officestayle/ "s3://${BUCKET:?set BUCKET}/officestayle/" --recursive --content-type image/jpeg
