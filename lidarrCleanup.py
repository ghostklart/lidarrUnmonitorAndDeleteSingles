import lidarr

from lidarr.models.artist_resource import ArtistResource
from lidarr.models.album_resource import AlbumResource
from lidarr.models.albums_monitored_resource import AlbumsMonitoredResource

API_KEY = '' # enter your IP key

configuration = lidarr.Configuration(
   host = "" # enter your lidarr host, with port 8686 probably, like http://localhost:8686
)

configuration.api_key['apikey'] = API_KEY
configuration.api_key['X-Api-Key'] = API_KEY

# neededz = [] # uncomment if you want to clean all singles
neededz = ['Yellowcard', 'mgk', 'Three Days Grace', 'Rise Against', 'Linkin Park', 'blink-182', 'All Time Low', 'Angels & Airwaves'] # here you set the artists to ignore

with lidarr.ApiClient(configuration) as api_client:
   artistz = []
   albumz = []
   api_instance = lidarr.ArtistApi(api_client)
   api_response = api_instance.list_artist()
   for artist in api_response:
      artist_dict = artist.to_dict()
      #print(artist_dict)
      # parse needed artist
      if artist_dict['artistName'] in neededz:
         pass
      else:
         # albums
         api_instance = lidarr.AlbumApi(api_client)
         api_response = api_instance.list_album(
            artist_id = artist_dict['id']
         )
         for album in api_response:
            album_data = album.to_dict()
            if album_data['albumType'] == 'Single':
               # unmonitor before delete
               unmonitor = {
                  "albumIds": [album_data['id']],
                  "monitored": False
               }
               albums_monitored_resource_instance = AlbumsMonitoredResource.from_dict(unmonitor)
               api_instance.put_album_monitor(albums_monitored_resource=albums_monitored_resource_instance)
               # delete file
               delete_files = True
               add_import_list_exclusion = False
               api_instance.delete_album(
                  album_data['id'], delete_files = delete_files, add_import_list_exclusion = add_import_list_exclusion
               )
            else:
               pass
