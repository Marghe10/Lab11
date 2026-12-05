from database.DB_connect import DBConnect
from model.stazione import Stazione

class DAO:
    """
    Implementare tutte le funzioni necessarie a interrogare il database.
    """
    # TODO
    @staticmethod
    def get_stazioni_collegate(year: int) -> list[Stazione]:
        """
        Restituisce le stazioni che appartengono ad almeno una tratta con anno <= year,
        ordinate per id.
        """
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("Errore di connessione al database.")
            return result

        cursor = cnx.cursor(dictionary=True)
        query = """SELECT DISTINCT s.id, s.nome, s.localita, s.altitudine, s.binari, s.attiva
                   FROM stazione s, \
                        tratta t
                   WHERE (s.id = t.id_stazione1 OR s.id = t.id_stazione2)
                     AND t.anno <= %s
                   ORDER BY s.id"""
        cursor.execute(query, (year,))
        for row in cursor:
            result.append(Stazione(id=row["id"],
                                   nome=row["nome"],
                                   localita=row["localita"],
                                   altitudine=row["altitudine"],
                                   binari=row["binari"],
                                   attiva=row["attiva"]))
        cursor.close()
        cnx.close()
        return result

    @staticmethod
    def get_tratte(year: int) -> list[tuple[int, int]]:
        """
        Restituisce le tratte con anno <= year come coppie (id_stazione1, id_stazione2).
        """
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("Errore di connessione al database.")
            return result

        cursor = cnx.cursor(dictionary=True)
        query = """SELECT t.id_stazione1, t.id_stazione2
                   FROM tratta t
                   WHERE t.anno <= %s"""
        cursor.execute(query, (year,))
        for row in cursor:
            result.append((row["id_stazione1"], row["id_stazione2"]))
        cursor.close()
        cnx.close()
        return result


