def queryT(cursor, connection, outputText):
    commands = ['''
SELECT * FROM MANAGES_CHILD WHERE ADULT_ID = 1''','''
SELECT * FROM CREATES_CHILD WHERE ADULT_ID = 1''','''
SELECT * FROM has_metadata where media_id = 101''','''
SELECT * FROM WRITES WHERE ACCOUNT_ID = 1''','''
SELECT * FROM has_review WHERE MEDIA_ID = 101''','''
SELECT * FROM HIDES WHERE ACCOUNT_ID = 3''','''
SELECT * FROM add_remove WHERE ACCOUNT_ID = 3''','''

SELECT m.MEDIA_ID, m.TITLE AS TV_SHOW, s.SEASON_ID, s.SEASON_TITLE, e.EPISODE_NUMBER, e.EPISODE_TITLE, e.EPISODE_SUMMARY
FROM MEDIA m JOIN TV_SHOW t ON m.MEDIA_ID = t.MEDIA_ID JOIN SEASON s ON t.MEDIA_ID = s.MEDIA_ID JOIN EPISODE e ON s.SEASON_ID = e.SEASON_ID ORDER BY m.TITLE, s.SEASON_ID, e.EPISODE_NUMBER''','''
SELECT a.FIRST_NAME, a.LAST_NAME FROM account a WHERE a.ACCOUNT_TYPE = 'ADULT' AND EXISTS ( SELECT 1 FROM CREATES_CHILD CC WHERE CC.ADULT_ID = A.ACCOUNT_ID )''','''
SELECT a.FIRST_NAME, a.LAST_NAME FROM account a WHERE a.ACCOUNT_TYPE = 'ADULT' AND EXISTS ( SELECT 1 FROM CREATES_CHILD CC WHERE CC.ADULT_ID = A.ACCOUNT_ID )''','''
SELECT MEDIA_ID, TITLE FROM media MINUS SELECT m.MEDIA_ID, m.TITLE FROM media m JOIN HAS_REVIEW hr ON m.MEDIA_ID = hr.MEDIA_ID''','''
SELECT a.ACCOUNT_ID, a.FIRST_NAME, a.LAST_NAME, COUNT(w.REVIEW_ID) AS TOTAL_REVIEWS FROM account a JOIN writes w ON a.ACCOUNT_ID = w.ACCOUNT_ID GROUP BY a.ACCOUNT_ID, a.FIRST_NAME, a.LAST_NAME HAVING COUNT(w.REVIEW_ID) >= 2 ORDER BY TOTAL_REVIEWS DESC''','''
SELECT m.MEDIA_ID, m.TITLE, COUNT(e.EPISODE_NUMBER) AS TOTAL_EPISODES, COUNT(DISTINCT s.SEASON_ID) AS TOTAL_SEASONS FROM media M JOIN tv_show tv ON m.MEDIA_ID = tv.MEDIA_ID JOIN season s ON tv.MEDIA_ID = s.MEDIA_ID JOIN episode e ON S.SEASON_ID = e.SEASON_ID GROUP BY m.MEDIA_ID, m.TITLE HAVING COUNT(E.EPISODE_NUMBER) >= 3 ORDER BY TOTAL_EPISODES DESC''','''
SELECT a.FIRST_NAME || ' ' || a.LAST_NAME AS Customer, a.ACCOUNT_TYPE AS Account_Type,
       COUNT(*) AS Transactions, SUM(c.AMOUNT_PAID) AS Total_Spent
FROM ACCOUNT a
JOIN contract c ON c.ACCOUNT_ID = a.ACCOUNT_ID
GROUP BY a.FIRST_NAME, a.LAST_NAME, a.ACCOUNT_TYPE
ORDER BY SUM(c.AMOUNT_PAID) DESC'''
    ]
    for i in commands:
        try:
            cursor.execute(i)
            out = cursor.fetchall()
            for ii in out:
                for j in ii:
                    outputText.insert("end", str(j) + ' ')
                outputText.insert("end", '\n')
        except Exception as e:
            print(e)
            outputText.insert('end','error at: '+i+'\n')
    connection.commit()
    outputText.insert('end','Finished queryT')


def queryT2(cursor, connection, outputText):
    commands = ['''
SELECT ACCOUNT_TYPE AS Account_Type, COUNT(*) AS Number_of_Accounts FROM ACCOUNT GROUP BY ACCOUNT_TYPE ORDER BY COUNT(*) DESC, ACCOUNT_TYPE''','''
SELECT PAYMENT_METHOD AS Payment_Method, COUNT(*) AS Adult_Accounts FROM ADULT_ACCOUNT GROUP BY PAYMENT_METHOD ORDER BY COUNT(*) DESC, PAYMENT_METHOD''','''


-- Q3 CHILD_ACCOUNT: Child account restrictions grouped by maximum age rating
SELECT MAX_AGE_RATING AS Max_Age_Rating, COUNT(*) AS Child_Accounts,
       ROUND(AVG(SPENDING_LIMIT), 2) AS AvgSpendingLimit,
       MAX(WATCH_TIME_LIMIT) AS MaxDailyWatchTimemin FROM CHILD_ACCOUNT
GROUP BY MAX_AGE_RATING
ORDER BY MAX_AGE_RATING''','''


-- Q4 ADMIN_ACCOUNT: Number of distinct administrator accounts
SELECT ACCOUNT_TYPE AS Role, COUNT(DISTINCT ACCOUNT_ID) AS Administrators
FROM ADMIN_ACCOUNT
GROUP BY ACCOUNT_TYPE
ORDER BY ACCOUNT_TYPE''','''


-- Q5 MEDIA: Catalogue size by media type with earliest and latest release
SELECT MEDIA_TYPE AS MediaType, COUNT(*) AS Titles,
       MIN(RELEASE_DATE) AS EarliestRelease, MAX(RELEASE_DATE) AS LatestRelease
FROM MEDIA
GROUP BY MEDIA_TYPE
ORDER BY MEDIA_TYPE''','''


-- Q6 MOVIE: Movies grouped by runtime category
SELECT CASE WHEN RUNTIME_MINUTES < 100 THEN Under100min
            WHEN RUNTIME_MINUTES <= 120 THEN 100to120min
            ELSE Over120min END AS RuntimeCategory,
       COUNT(*) AS Movies, ROUND(AVG(RUNTIME_MINUTES)) AS AvgRuntimemin
FROM MOVIE
GROUP BY CASE WHEN RUNTIME_MINUTES < 100 THEN Under100min
              WHEN RUNTIME_MINUTES <= 120 THEN 100to120min
              ELSE Over120min END
ORDER BY AVG(RUNTIME_MINUTES)'''
    ]

    for i in commands:
        try:
            cursor.execute(i)
            out = cursor.fetchall()
            for ii in out:
                for j in ii:
                    outputText.insert("end", str(j) + ' ')
                outputText.insert("end", '\n')
        except Exception as e:
            print(e)
            outputText.insert('end','error at: '+i+'\n')
    connection.commit()
    outputText.insert('end','Finished Q2')


def viewT(cursor, connection, outputText):
    commands = ['''
-- ======================================================
-- PART 2: VIEWS
-- ======================================================


-- V1: Every review with its title, author and whether an admin hid it
-- (LEFT JOIN on HIDES so reviews that were never hidden still show up)
CREATE OR REPLACE VIEW DETAILED_REVIEWS AS
SELECT r.REVIEW_ID, m.TITLE AS MEDIA_TITLE, a.USERNAME AS REVIEWER, r.RATING,
       r.REVIEW_TITLE, r.REVIEW_DATE,
       CASE WHEN h.REVIEW_ID IS NULL THEN 'VISIBLE' ELSE 'HIDDEN' END AS STATUS,
       h.ACCOUNT_ID AS HIDDEN_BY, h.HIDDEN_DATE
FROM REVIEWS r
JOIN HAS_REVIEW hr ON hr.REVIEW_ID = r.REVIEW_ID
JOIN MEDIA m ON m.MEDIA_ID = hr.MEDIA_ID
JOIN WRITES w ON w.REVIEW_ID = r.REVIEW_ID
JOIN ACCOUNT a ON a.ACCOUNT_ID = w.ACCOUNT_ID
LEFT JOIN HIDES h ON h.REVIEW_ID = r.REVIEW_ID''','''


SELECT MEDIA_TITLE AS 'Title', REVIEWER AS 'Reviewer', RATING AS 'Stars',
       REVIEW_TITLE AS 'Review', REVIEW_DATE AS 'Date', STATUS AS 'Status'
FROM DETAILED_REVIEWS
ORDER BY MEDIA_TITLE, REVIEW_DATE''','''

SELECT USERNAME AS 'Customer', TITLE AS 'Title', MEDIA_TYPE AS 'Type',
       CONTRACT_TYPE AS 'Access', EXPIRY_DATE AS 'Expires'
FROM CUSTOMER_LIBRARY
ORDER BY USERNAME, TITLE''','''


SELECT TITLE AS 'Title', MEDIA_TYPE AS 'Type', PURCHASES AS 'Purchases',
       RENTALS AS 'Rentals', REVENUE AS 'Revenue ($)'
FROM SALES_BY_TITLE
ORDER BY REVENUE DESC, TITLE''','''


-- V4: Catalogue details with genre, age rating, listed rating and user review average
CREATE OR REPLACE VIEW CATALOGUE_DETAILS AS
SELECT m.MEDIA_ID, m.TITLE, m.MEDIA_TYPE, md.GENRE, md.AGE_RATING,
       md.AVERAGE_RATING AS LISTED_RATING,
       ROUND(AVG(r.RATING), 1) AS USER_REVIEW_AVG,
       COUNT(r.REVIEW_ID) AS REVIEW_COUNT
FROM MEDIA m
JOIN HAS_METADATA hm ON hm.MEDIA_ID = m.MEDIA_ID
JOIN METADATA md ON md.METADATA_ID = hm.METADATA_ID
LEFT JOIN HAS_REVIEW hr ON hr.MEDIA_ID = m.MEDIA_ID
LEFT JOIN REVIEWS r ON r.REVIEW_ID = hr.REVIEW_ID
GROUP BY m.MEDIA_ID, m.TITLE, m.MEDIA_TYPE, md.GENRE, md.AGE_RATING, md.AVERAGE_RATING''','''


SELECT TITLE AS 'Title', GENRE AS 'Genre', AGE_RATING AS 'Age Rating',
       LISTED_RATING AS 'Listed Rating', USER_REVIEW_AVG AS 'User Avg', REVIEW_COUNT AS 'Reviews'
FROM CATALOGUE_DETAILS
ORDER BY USER_REVIEW_AVG DESC NULLS LAST, TITLE'''    
    ]


    for i in commands:
        try:
            cursor.execute(i)
            out = cursor.fetchall()
            for ii in out:
                for j in ii:
                    outputText.insert("end", str(j) + ' ')
                outputText.insert("end", '\n')
        except Exception as e:
            print(e)
            outputText.insert('end','error at: '+i+'\n')
    connection.commit()
    outputText.insert('end', 'Finished viewT')

