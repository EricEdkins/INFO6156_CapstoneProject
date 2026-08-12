class Camera {
  final int id;
  final int idUser;
  final String alias;
  final String url;
  final String urlrtsp;
  final String location;
  final String name;
  final int sourcetype;

  Camera({
    required this.id,
    required this.idUser,
    required this.alias,
    required this.url,
    required this.urlrtsp,
    required this.location,
    required this.name,
    required this.sourcetype,
  });

  factory Camera.fromJson(Map<String, dynamic> json) {
    return Camera(
      id: json['id'] as int,
      idUser: json['iduser'] as int,
      alias: json['alias'] as String,
      url: json['url'] as String,
      urlrtsp: json['urlrtsp'] as String,
      location: json['location'] as String,
      name: json['name'] as String,
      sourcetype: json['sourcetype'] as int,
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'id': id,
      'idUser': idUser,
      'alias': alias,
      'url': url,
      'urlrtsp': urlrtsp,
      'location': location,
      'name': name,
      'sourcetype': sourcetype,
    };
  }
}
