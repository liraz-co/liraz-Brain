#!/bin/bash
# Uploads upload/*.jpg to s3://konimbo-stores/officestayle /  (note: folder name has a trailing space, as in the client's example URL)
aws s3 cp upload/ "s3://konimbo-stores/officestayle /" --recursive --region eu-west-1 --content-type image/jpeg
